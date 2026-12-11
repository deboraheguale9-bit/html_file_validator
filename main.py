import sys
from validator import validate_html

def main():
   
    if len(sys.argv) != 2:
        print("Usage: python main.py <path_to_html_file>")
        sys.exit(1)

    file_path = sys.argv[1]

    
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            html_content = file.read()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    
    result = validate_html(html_content)
    print(result)

if __name__ == "__main__":
    main()