from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def main():
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print()

    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))
    print()

    print("Result for '../' directory:")
    print(get_files_info("calculator", "../"))
    print()

    print("Result for reading main.py:")
    print(get_file_content("calculator", "main.py"))
    print()

    print("Result for running main.py:")
    print(run_python_file("calculator", "main.py"))
    print()

    print("Result for writing demo file:")
    print(write_file("calculator", "pkg/demo.txt", "hello from the agent"))


if __name__ == "__main__":
    main()
