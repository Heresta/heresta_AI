from functions.get_files_info import get_files_info

def main():
    print("--- Test 1 ---")
    print("Expected outcome: \n" 
    "Result for current directory: \n" 
    "- main.py: file_size=719 bytes, is_dir=False \n"
    "- tests.py: file_size=1331 bytes, is_dir=False \n"
    "- pkg: file_size=44 bytes, is_dir=True")
    print("Actual outcome:" )
    print(get_files_info("calculator", "."))
    print("------------- \n"
        "--- Test 2 ---")
    print("Expected outcome: \n"
    "Result for 'pkg' directory: \n"
    "- calculator.py: file_size=1721 bytes, is_dir=False \n"
    "- render.py: file_size=376 bytes, is_dir=False")
    print("Actual outcome:" )
    print(get_files_info("calculator", "pkg"))
    print("------------- \n"
        "--- Test 3 ---")
    print("Expected outcome: \n"
    "Result for '/bin' directory: \n"
    "Error: Cannot list '/bin' as it is outside the permitted working directory")
    print("Actual outcome:" )
    print(get_files_info("calculator", "/bin"))
    print("------------- \n"
        "--- Test 4 ---")
    print("Expected outcome: \n"
    "Result for '../' directory: \n"
    "Error: Cannot list '../' as it is outside the permitted working directory")
    print("Actual outcome:" )
    print(get_files_info("calculator", "../"))

if __name__ == "__main__":
    main()
