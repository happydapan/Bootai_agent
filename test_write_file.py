from functions.write_file import write_file


write1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(f"Result for file 'lorem.txt':"+"\n"+f"{write1}")
write2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(f"Result for file 'pkg/morelorem.txt':"+"\n"+f"{write2}")
write3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(f"Result for file '/tmp/temp.txt':"+"\n"+f"{write3}")