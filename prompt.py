"""
Prompts for Excel data processing and summarization
"""

# Default prompt for Excel data summarization
EXCEL_SUMMARY_PROMPT = """Please provide a concise and comprehensive summary of this Excel file data:

{content}

Include in your analysis:
1. What the data represents and its purpose
2. Key information and structure of the dataset
3. Column descriptions and their significance
4. Important observations, patterns, and trends
5. Notable data characteristics and anomalies
6. Any correlations or relationships between data points
7. Summary statistics or aggregate insights

Format your response in a clear, structured manner."""

# Alternative prompt for detailed analysis
EXCEL_DETAILED_ANALYSIS_PROMPT = """Perform a detailed analysis of this Excel file data:

{content}

Provide:
1. Data Overview
   - What does this data represent?
   - Overall purpose and context

2. Structural Analysis
   - Number of records and fields
   - Data types and formats
   - Missing or unusual values

3. Key Insights
   - Main findings and patterns
   - Trends and correlations
   - Statistical highlights

4. Data Quality Assessment
   - Completeness and consistency
   - Potential data quality issues
   - Recommendations for improvement

5. Business Implications
   - Key metrics and KPIs
   - Performance indicators
   - Actionable insights"""

# Prompt for organizing shirt-related Excel files by size
SHIRT_ORGANIZATION_PROMPT = """You are a data organization assistant specializing in inventory management.

Given the following Excel file data about shirts:

{content}

Please organize and restructure this data by shirt size in the following order:
XS (Extra Small) → S (Small) → M (Medium) → L (Large) → XL (Extra Large) → XXL (2XL) → XXXL (3XL)

For each size category:
1. List all shirt records belonging to that size
2. Maintain all original column information from the source data
3. Group related attributes together
4. Preserve quantity/count information for each item
5. Keep track of any relevant metadata (color, style, material, etc.)

Output format:
- Create a clear, organized table structure sorted by size
- Use consistent formatting for easy reading
- Include summary statistics for each size category (count of items, total quantity, etc.)
- Ensure all required fields are preserved from the original file

The output should be ready to be exported as an organized Excel file named "{filename}-organized.xlsx"
where {filename} is the original file name without extension."""

# Alternative prompt for executive summary
EXCEL_EXECUTIVE_SUMMARY_PROMPT = """Create an executive summary of this Excel file data:

{content}

Provide a high-level overview suitable for business stakeholders:
1. What is this data about?
2. Key metrics and numbers
3. Main conclusions
4. Critical insights for decision-making
5. Recommendations

Keep it concise and focused on business value."""

# Quick summary prompt - minimal output
EXCEL_QUICK_SUMMARY_PROMPT = """Summarize this Excel file data in 3-4 sentences:

{content}

Focus on: what the data is, key findings, and main characteristics."""
