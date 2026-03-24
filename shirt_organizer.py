"""
Shirt Organization Module - Intelligently organizes Excel files by shirt size
Supports multiple file formats through LLM-powered format detection and reorganization
"""
import os
import json
import pandas as pd
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# Load environment variables
load_dotenv()

# Define standard size order
SIZE_ORDER = {
    'PP': 0, 'P': 1, 'M': 2, 'G': 3, 
    'GG': 4, 'XG': 5, 'XXG': 6,
    'XS': 0, 'S': 1, 'L': 3, 'XL': 4, 'XXL': 5, 'XXXL': 6
}


class ShirtOrganizer:
    """Intelligently organizes shirt-related Excel files by shirt size"""
    
    def __init__(self):
        """Initialize the OpenAI model"""
        self.model = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def get_file_base_name(self, file_path: str) -> str:
        """Extract the base file name without extension"""
        return os.path.splitext(os.path.basename(file_path))[0]
    
    def get_output_file_path(self, file_path: str) -> str:
        """Generate the output file path with -organized suffix"""
        base_name = self.get_file_base_name(file_path)
        directory = os.path.dirname(file_path) or "."
        return os.path.join(directory, f"{base_name}-organized.xlsx")
    
    def load_excel_safe(self, file_path: str) -> pd.DataFrame:
        """Safely load Excel file without headers to preserve structure"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Excel file not found: {file_path}")
        
        try:
            # Always load without header to preserve full structure
            df = pd.read_excel(file_path, header=None)
            return df
        except Exception as e:
            raise ValueError(f"Error reading Excel file: {e}")
    
    def analyze_file_structure(self, file_path: str) -> str:
        """
        Use LLM to analyze the Excel file structure and determine size column/format
        
        Args:
            file_path: Path to the Excel file
            
        Returns:
            JSON string with format analysis
        """
        df = self.load_excel_safe(file_path)
        
        # Get preview of the data
        preview = f"First 25 rows:\n{df.head(25).to_string()}\n\n"
        preview += f"Shape: {df.shape}\n"
        
        analysis_prompt = f"""Analyze this Excel file structure and provide a JSON response:

{preview}

Identify and respond with a JSON object containing:
1. "format_type": One of "column_with_sizes" (size in a column), "matrix_format" (sizes as columns with X marks), or "unknown"
2. "size_column": Column name/index that contains sizes (if format_type is "column_with_sizes"), or null
3. "student_column": Column name or header text for student names
4. "size_values": List of unique size values found (e.g., ["PP", "P", "M", "G", "GG", "XG", "XXG"])
5. "size_columns": List of column headers that are size headers (if format_type is "matrix_format"), or empty list
6. "confidence": Your confidence level (0-1)
7. "notes": Brief explanation

Respond ONLY with valid JSON, no other text."""
        
        message = HumanMessage(content=analysis_prompt)
        response = self.model.invoke([message])
        
        return response.content
    
    def reorganize_by_analysis(self, file_path: str, analysis: dict) -> pd.DataFrame:
        """
        Reorganize Excel file based on LLM analysis
        
        Args:
            file_path: Path to the Excel file
            analysis: Dictionary with format analysis from LLM
            
        Returns:
            Reorganized DataFrame
        """
        df = self.load_excel_safe(file_path)
        
        format_type = analysis.get("format_type", "unknown")
        
        if format_type == "column_with_sizes":
            return self._reorganize_column_format(df, analysis)
        elif format_type == "matrix_format":
            return self._reorganize_matrix_format(df, analysis)
        else:
            raise ValueError(f"Unable to reorganize: unknown format type or unsupported format")
    
    def _reorganize_column_format(self, df: pd.DataFrame, analysis: dict) -> pd.DataFrame:
        """Reorganize when sizes are in a single column"""
        size_col = analysis.get("size_column")
        
        if size_col is None:
            raise ValueError("Size column not identified")
        
        # Find header row
        header_row_idx = self._find_header_row(df)
        headers = df.iloc[header_row_idx].tolist()
        
        # Convert column name to index
        if isinstance(size_col, str):
            # Find the column index by looking for the size column name
            size_col_idx = None
            for idx, header in enumerate(headers):
                if isinstance(header, str) and size_col.upper() in str(header).upper():
                    size_col_idx = idx
                    break
            
            if size_col_idx is None:
                raise ValueError(f"Size column '{size_col}' not found in headers: {headers}")
        else:
            size_col_idx = size_col
        
        # Separate metadata from data
        metadata_rows = df.iloc[:header_row_idx + 1].copy()
        data_rows = df.iloc[header_row_idx + 1:].copy().reset_index(drop=True)
        
        # Remove rows with NaN in size column
        data_rows = data_rows[data_rows.iloc[:, size_col_idx].notna()].copy()
        
        # Add sort column
        size_values = analysis.get("size_values", [])
        data_rows['_sort'] = data_rows.iloc[:, size_col_idx].map(lambda x: SIZE_ORDER.get(x, 999))
        data_rows = data_rows.sort_values('_sort').drop(columns=['_sort']).reset_index(drop=True)
        
        # Recombine
        return pd.concat([metadata_rows, data_rows], ignore_index=True)
    
    def _reorganize_matrix_format(self, df: pd.DataFrame, analysis: dict) -> pd.DataFrame:
        """Reorganize when sizes are represented as columns with X marks"""
        size_columns = analysis.get("size_columns", [])
        
        if not size_columns:
            raise ValueError("Size columns not identified")
        
        # Find header row
        header_row_idx = self._find_header_row(df)
        headers = df.iloc[header_row_idx].tolist()
        
        # Map size column names to indices
        size_col_indices = []
        for size_name in size_columns:
            if size_name in headers:
                idx = headers.index(size_name)
                size_col_indices.append((idx, size_name))
        
        if not size_col_indices:
            raise ValueError("Size columns not found in headers")
        
        # Separate metadata from data
        metadata_rows = df.iloc[:header_row_idx + 1].copy()
        data_rows = df.iloc[header_row_idx + 1:].copy().reset_index(drop=True)
        
        # Determine size for each student
        def get_row_size(row):
            for col_idx, size_name in size_col_indices:
                val = row.iloc[col_idx]
                if pd.notna(val) and str(val).upper() == 'X':
                    return size_name
            return None
        
        # Add sort column
        data_rows['_row_size'] = data_rows.apply(get_row_size, axis=1)
        data_rows = data_rows[data_rows['_row_size'].notna()].copy()  # Keep only rows with size
        data_rows['_sort_order'] = data_rows['_row_size'].map(lambda x: SIZE_ORDER.get(x, 999))
        data_rows = data_rows.sort_values('_sort_order').drop(columns=['_row_size', '_sort_order']).reset_index(drop=True)
        
        # Recombine
        return pd.concat([metadata_rows, data_rows], ignore_index=True)
    
    def _find_header_row(self, df: pd.DataFrame) -> int:
        """Find the row that contains the headers (first row with size columns or field names)"""
        for idx, row in df.iterrows():
            row_str = ' '.join([str(x).upper() for x in row if pd.notna(x)])
            # Look for size indicators, standard header fields, or TAMANHO (Portuguese for size)
            if any(pattern in row_str for pattern in ['TAMANHO', 'TAMANHO', 'PP', 'NOME DO ALUNO', 'QT', 'NOME DA CAMISA', 'EQUIPE']):
                # Make sure this is a header row by checking if it has text headers, not student data
                # Header rows typically have 2+ text values in a row
                text_count = sum(1 for x in row if pd.notna(x) and isinstance(x, str))
                if text_count >= 2:
                    return idx
        # Fallback: assume row 4 or row with most non-null values
        return df.iloc[:10].apply(lambda row: row.notna().sum(), axis=1).idxmax()
    
    def copy_and_organize(self, file_path: str, output_file_path: str = None) -> tuple:
        """
        Analyze, reorganize, and save the Excel file
        
        Args:
            file_path: Path to the Excel file
            output_file_path: Optional custom path for the output file
            
        Returns:
            Tuple of (summary_message, output_file_path)
        """
        # Generate output file path if not provided
        if output_file_path is None:
            output_file_path = self.get_output_file_path(file_path)
        
        try:
            # Step 1: Analyze file structure using LLM
            print("📊 Analyzing file structure...")
            analysis_json = self.analyze_file_structure(file_path)
            analysis = json.loads(analysis_json)
            
            print(f"📋 Format detected: {analysis.get('format_type')}")
            print(f"📋 Confidence: {analysis.get('confidence')}")
            
            if analysis.get('confidence', 0) < 0.5:
                return f"⚠ Low confidence in file format analysis. Analysis: {analysis.get('notes')}", output_file_path
            
            # Step 2: Reorganize based on analysis
            print("🔄 Reorganizing data by shirt size...")
            organized_df = self.reorganize_by_analysis(file_path, analysis)
            
            # Step 3: Save to output file
            print(f"💾 Saving organized file...")
            organized_df.to_excel(output_file_path, index=False)
            
            # Step 4: Generate summary
            format_desc = analysis.get('format_type')
            summary = f"""✓ Successfully organized shirt data by size!

Format Detected: {format_desc}
File Structure: {analysis.get('notes')}
Size Values Found: {', '.join(analysis.get('size_values', []))}
Output File: {output_file_path}

Students have been reorganized from smallest to largest size."""
            
            return summary, output_file_path
            
        except json.JSONDecodeError as e:
            return f"✗ Error parsing LLM response: {e}\nResponse: {analysis_json}", output_file_path
        except Exception as e:
            return f"✗ Error organizing file: {e}", output_file_path


def organize_shirt_file(file_path: str, output_file_path: str = None) -> tuple:
    """
    Convenience function to organize a shirt Excel file with intelligent format detection
    
    Args:
        file_path: Path to the Excel file containing shirt data
        output_file_path: Optional custom path for the output file
        
    Returns:
        Tuple of (organization_summary, output_file_path)
    """
    organizer = ShirtOrganizer()
    return organizer.copy_and_organize(file_path, output_file_path)


if __name__ == "__main__":
    print("Shirt Organizer Module Loaded")
