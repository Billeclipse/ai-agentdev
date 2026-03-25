from config import MAX_CHARS
from functions.get_file_content import get_file_content


TRUNCATION_SUFFIX = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'


def main():
    lorem_content = get_file_content("calculator", "lorem.txt")
    print("Result for lorem.txt truncation:")
    print(f"Length: {len(lorem_content)}")
    print(f"Ends with truncation message: {lorem_content.endswith(TRUNCATION_SUFFIX)}")
    print()

    print("Result for main.py:")
    print(get_file_content("calculator", "main.py"))
    print()

    print("Result for pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    print("Result for /bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print("Result for pkg/does_not_exist.py:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))


if __name__ == "__main__":
    main()
