from functions.get_file_content import get_file_content


def main():
    # Test 1: Large file and truncation
    print("Result for current directory")
    result = get_file_content("calculator", "lorem.txt")

    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: { 'truncated' in result}")

    # Test 2: Read main.py
    print("\nResult for main.py:")
    print(get_file_content("calculator", "main.py"))

    # Test 3: Read calculator.py
    print("\nResult for pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))

    # Test 4: Try accessing a file outside the permitted directory
    print("\nResult for /bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))

    # Test 5: Try accessing a nonexistent file
    print("\nResult for nonexistent file:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()