#f=open("practic.txt" , "w+")
#f.write("This is a test string")
#f.close()

import os
#print(os.getcwd())

#print(os.listdir())

#print(os.listdir('c://Users'))

import shutil
#shutil.move("practic.txt" , 'c://Users')


import send2trash
#print(os.listdir())
send2trash.send2trash('practic.txt')

for folder , sub_folders , files in os.walk(os.getcwd()):
    print(f"Currently looking at {folder}")
    print("\n")
    print(f"The Sub folders are : ")
    for sub_folder in sub_folders:
        print(f"\t Sub folders {sub_folder} ")
    print("\n")
    print(f"The Files are : ")
    for file in files:
        print(f"\t Files at {file}")
