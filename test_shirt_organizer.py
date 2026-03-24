"""
Test script to demonstrate shirt organization functionality
"""
from shirt_organizer import organize_shirt_file

def main():
    """Test the shirt organizer with actual data"""
    
    # Use the shirt-related Excel file if it exists
    file_path = "2 SERIE NATAL.xlsx"
    
    print(f"Testing shirt organization with: {file_path}")
    print("=" * 70)
    
    try:
        # Organize the shirt file
        summary, output_path = organize_shirt_file(file_path)
        
        print(f"\nOrganization Summary:\n{'-' * 70}")
        print(summary)
        print(f"{'-' * 70}")
        
        print(f"\n✓ Organized file created at: {output_path}")
        print("✓ Shirt organization successful!")
        
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print(f"Make sure the file '{file_path}' exists in the current directory")
    except Exception as e:
        print(f"✗ Error organizing shirt file: {e}")


if __name__ == "__main__":
    main()
