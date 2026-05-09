from functions.get_file_content import get_file_content

content1 = get_file_content("calculator", "lorem.txt")
print(f"Content of lorem.txt in calculator directory:"+"\n"+f"{content1}")
content2 = get_file_content("calculator", "main.py")
print(f"Content of main.py in calculator directory:"+"\n"+f"{content2}")
content3 = get_file_content("calculator", "pkg/calculator.py")
print(f"Content of pkg/calculator.py in calculator directory:"+"\n"+f"{content3}")
content4 = get_file_content("calculator", "/bin/cat")
print(f"Content of /bin/cat in calculator directory:"+"\n"+f"{content4}")
content5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"Content of pkg/does_not_exist.py in calculator directory:"+"\n"+f"{content5}")