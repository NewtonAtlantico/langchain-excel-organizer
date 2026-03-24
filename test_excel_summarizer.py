"""
Test script to demonstrate Excel file summarization with Langchain
"""
from excel_summarizer import summarize_excel

def main():
    """Test the Excel summarizer"""
    
    # Path to the sample Excel file
    file_path = "2 SERIE NATAL.xlsx"
    
    print(f"Loading and summarizing Excel file: {file_path}")
    print("-" * 60)
    
    try:
        summary = summarize_excel(file_path)
        print("Summary Generated:\n")
        print(summary)
        print("-" * 60)
        print("✓ Excel summarization successful!")
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print("Make sure sample_data.xlsx exists")
    except Exception as e:
        print(f"✗ Error summarizing Excel file: {e}")

if __name__ == "__main__":
    main()
