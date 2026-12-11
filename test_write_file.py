from functions.write_file import write_file

def main():
    # Test 1: Overwrite an existing file
    print(write_file(
        "calculator",
        "lorem.txt",
        "wait, this isn't lorem ipsum"
    ))

    # Test 2: Create a file inside an existing subdirectory
    print(write_file(
        "calculator",
        "pkg/morelorem.txt",
        "lorem ipsum dolor sit amet"
    ))

    # Test 3: Attempt to write outside the permitted directory
    print(write_file(
        "calculator",
        "/tmp/temp.txt",
        "this should not be allowed"
    ))


if __name__ == "__main__":
    main()
