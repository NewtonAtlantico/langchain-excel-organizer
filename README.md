# Smart-Excel

## Project Overview
Smart-Excel is an app that leverages Langchain to read Excel files, sort them based on a prompt, and output the sorted files back to the user.

## Implementation Progress

### Step 1: Scaffold Minimal Python Project ✓
- Created `main.py` with a basic hello world print statement
- Set up Pipenv for dependency management
- Created virtual environment successfully
- Project can be run with: `pipenv run python main.py`
- Dependencies file: `Pipfile` and `Pipfile.lock`

### Step 2: Add Langchain & OpenAI Integration ✓
- Installed Langchain dependencies:
  - `langchain` - Core Langchain framework
  - `langchain-openai` - OpenAI integration for Langchain
  - `python-dotenv` - Environment variable management
- Created `test_langchain.py` to verify integration works
- Configured OpenAI API key from `.env` file
- Successfully tested: Langchain can communicate with OpenAI GPT-3.5-turbo model
- Test command: `pipenv run python test_langchain.py`

### Step 3: Excel File Loader & Summarization ✓
- Installed Langchain's UnstructuredExcelLoader dependencies:
  - `langchain-community` - Community loaders for Langchain
  - `unstructured[xlsx]` - Unstructured file parsing with Excel support
  - `openpyxl` - Excel file parsing backend
  - `pillow` & `python-pptx` - Image and document processing
- Created `excel_summarizer.py` module with:
  - `ExcelSummarizer` class using Langchain's UnstructuredExcelLoader
  - `load_excel()` method using UnstructuredExcelLoader for robust Excel parsing
  - `summarize()` method to generate AI-powered summaries of Excel data
  - Document-based processing pipeline for better file handling
- Features:
  - Takes a file path string as input
  - Reads Excel file using Langchain's UnstructuredExcelLoader
  - Leverages unstructured library for robust data extraction
  - Generates comprehensive summary using OpenAI
  - Error handling for missing files and read errors
- Created `sample_data.xlsx` with employee data for testing
- Created `test_excel_summarizer.py` to demonstrate functionality
- Test command: `pipenv run python test_excel_summarizer.py`

### Step 4: Prompt Configuration ✓
- Created `prompt.py` as a dedicated module for prompt management
- Defined multiple prompt templates for different analysis types:
  - `EXCEL_SUMMARY_PROMPT` - Default comprehensive summary prompt
  - `EXCEL_DETAILED_ANALYSIS_PROMPT` - In-depth analysis with multiple sections
  - `EXCEL_EXECUTIVE_SUMMARY_PROMPT` - Business-focused executive summary
  - `EXCEL_QUICK_SUMMARY_PROMPT` - Concise 3-4 sentence summary
- Updated `excel_summarizer.py` to:
  - Import and use prompts from `prompt.py`
  - Accept optional `prompt_template` parameter in `ExcelSummarizer` class
  - Support custom prompts for different use cases
  - Maintain backward compatibility with default prompt
- Features:
  - Centralized prompt management
  - Easy to modify and extend prompts
  - Reusable across the application
  - Supports {content} placeholder for dynamic content injection
- Test command: `pipenv run python test_excel_summarizer.py`

### Step 5: Shirt Organization Prompt ✓
- Created specialized prompt template for shirt-related Excel files:
  - `SHIRT_ORGANIZATION_PROMPT` in `prompt.py`
  - Organizes shirt inventory data by size (XS → S → M → L → XL → XXL → XXXL)
  - Preserves all original column information and metadata
  - Groups related attributes (color, style, material, etc.)
  - Maintains quantity/count tracking for each item
- Features:
  - Sorts shirt data by standardized size order
  - Generates summary statistics for each size category
  - Output is formatted as organized table structure
  - Ready for export as "{filename}-organized.xlsx"
  - Handles color, style, material, and other shirt attributes
  - Can be integrated with `ExcelSummarizer` for shirt inventory files
- Usage: Pass `SHIRT_ORGANIZATION_PROMPT` to `ExcelSummarizer` class for shirt file processing

### Step 6: Shirt Organization Function ✓
- Created `shirt_organizer.py` module for handling shirt file organization and copying
- Implemented `ShirtOrganizer` class with methods:
  - `load_excel()` - Loads Excel files using UnstructuredExcelLoader
  - `get_output_file_path()` - Generates output file path with "-organized" suffix
  - `organize_by_size()` - Organizes shirt data by size using SHIRT_ORGANIZATION_PROMPT
  - `copy_and_organize()` - Copies original file to organized version with AI summary
- Implemented `organize_shirt_file()` convenience function for easy access
- Features:
  - Automatic output file naming: "{filename}-organized.xlsx"
  - Copies and organizes shirt data in one operation
  - Leverages AI-powered sorting using SHIRT_ORGANIZATION_PROMPT
  - Full error handling for missing files and processing issues
  - Supports custom output file paths
- Usage:
  ```python
  from shirt_organizer import organize_shirt_file
  summary, output_path = organize_shirt_file("shirts.xlsx")
  ```

### Step 7: Shirt Organizer Test ✓
- Created `test_shirt_organizer.py` test file for comprehensive testing
- Tests the complete shirt organization workflow:
  - Loads shirt inventory Excel files (e.g., "2 SERIE NATAL.xlsx")
  - Calls `organize_shirt_file()` function
  - Generates organized output file with "-organized" suffix
  - Displays AI-generated organization summary
  - Provides detailed error handling and feedback
- Test Results:
  - Successfully organizes shirt data by size
  - Creates output file: "2 SERIE NATAL-organized.xlsx"
  - Generates comprehensive LLM analysis of shirt organization
  - Full end-to-end testing verified
- Test command: `pipenv run python test_shirt_organizer.py`

## Getting Started
```bash
# Activate the virtual environment
pipenv shell

# Or run commands directly within the virtual environment
pipenv run python main.py
```
