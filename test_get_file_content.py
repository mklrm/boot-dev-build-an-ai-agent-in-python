from functions.get_file_content import get_file_content
import config

MAX_CHARS = 10000

print("Result for calculator/lorem.txt:")
file_content = get_file_content("calculator", "lorem.txt")

if len(file_content) > MAX_CHARS:
    print(file_content[MAX_CHARS:])

print()

print("Result for calculator/main.py")
print(get_file_content("calculator", "main.py"))
print()

print("Result for calculator/pkg/calculator.py")
print(get_file_content("calculator", "pkg/calculator.py"))
print()

print("Result for calculator/bin/cat")
print(get_file_content("calculator", "/bin/cat"))
print()

print("Result for calculator/pkg/does_not_exits.py")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
print()
