from functions.get_files_info import get_files_info

info1 = get_files_info("calculator", ".")
print(f"Result for current directory:"+"\n"+f"{info1}")
info2 = get_files_info("calculator", "pkg")
print(f"Result for pkg directory:"+"\n"+f"{info2}")
info3 = get_files_info("calculator", "/bin")
print(f"Result for /bin directory:"+"\n"+f"{info3}")
info4 = get_files_info("calculator", "../")
print(f"Result for ../ directory:"+"\n"+f"{info4}")