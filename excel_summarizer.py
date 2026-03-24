"""
Excel File Loader and Summarizer using Langchain's UnstructuredExcelLoader
"""
import os
from dotenv import load_dotenv
from langchain_community.document_loaders import UnstructuredExcelLoader
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from prompt import EXCEL_SUMMARY_PROMPT, SHIRT_ORGANIZATION_PROMPT

# Load environment variables
load_dotenv()


class ExcelSummarizer:
    """Loads Excel files using Langchain's UnstructuredExcelLoader and generates summaries"""
    
    def __init__(self, prompt_template: str = EXCEL_SUMMARY_PROMPT):
        """
        Initialize the OpenAI model
        
        Args:
            prompt_template: Custom prompt template. Must include {content} placeholder
        """
        self.model = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0,
            api_key=os.getenv("OPENAI_API_KEY")
        )
        self.prompt_template = prompt_template
    
    def load_excel(self, file_path: str) -> list:
        """
        Load an Excel file using UnstructuredExcelLoader
        
        Args:
            file_path: Path to the Excel file
            
        Returns:
            List of Document objects containing the Excel data
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Excel file not found: {file_path}")
        
        try:
            loader = UnstructuredExcelLoader(file_path)
            documents = loader.load()
            return documents
        except Exception as e:
            raise ValueError(f"Error reading Excel file: {e}")
    
    def summarize(self, file_path: str) -> str:
        """
        Load an Excel file and generate a summary using Langchain
        
        Args:
            file_path: Path to the Excel file
            
        Returns:
            Summary of the Excel data
        """
        # Load the Excel file using UnstructuredExcelLoader
        documents = self.load_excel(file_path)
        
        # Combine all document content
        content = "\n".join([doc.page_content for doc in documents])
        
        # Create a message for the LLM to summarize using the prompt template
        prompt_text = self.prompt_template.format(content=content)
        message = HumanMessage(content=prompt_text)
        
        # Get summary from Langchain
        response = self.model.invoke([message])
        
        return response.content


def summarize_excel(file_path: str, prompt_template: str = EXCEL_SUMMARY_PROMPT) -> str:
    """
    Convenience function to summarize an Excel file
    
    Args:
        file_path: Path to the Excel file
        prompt_template: Optional custom prompt template
        
    Returns:
        Summary of the Excel data
    """
    summarizer = ExcelSummarizer(prompt_template=prompt_template)
    return summarizer.summarize(file_path)


def organize_shirts(file_path: str) -> str:
    """
    Organize shirt inventory data from an Excel file sorted by size
    
    Args:
        file_path: Path to the Excel file containing shirt data
        
    Returns:
        Organized shirt data sorted by size (XS → S → M → L → XL → XXL → XXXL)
    """
    summarizer = ExcelSummarizer(prompt_template=SHIRT_ORGANIZATION_PROMPT)
    return summarizer.summarize(file_path)


if __name__ == "__main__":
    # This can be used for testing
    print("Excel Summarizer Module Loaded")
