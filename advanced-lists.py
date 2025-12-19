import os


folders = input("please provide a folder names with spaces in between:").split()
print(folders)#

for folder in folders:
   try:
        files = os.listdir(folder)
   except FileNotFoundError:
        print("please proviode a valid folder name, looks like this folder does not exist: " + folder)
        break
   except PermissionError:
       break
   print("No access to this folder: " + folder)
   print("====listing files in folder - " + folder)
   print(files)

   for file in files:
       print(file)

    