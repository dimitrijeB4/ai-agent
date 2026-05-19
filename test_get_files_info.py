from functions.get_files_info import get_files_info

if __name__ == "__main__":
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print()
    print("Result for current directory:")
    print(get_files_info("calculator", "pkg"))
    print()
    print("Result for current directory:")
    print(get_files_info("calculator", "/bin"))
    print()
    print("Result for current directory:")
    print(get_files_info("calculator", "../"))
    print()


