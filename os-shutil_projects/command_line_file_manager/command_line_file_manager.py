import os
import shutil
from datetime import datetime
while True:
    cwd = os.getcwd()
    print("\n=== Command Line File Manager ===")
    print(f"Current working directory \n {cwd}")
    print("1. List files and folders")
    print("2. Change directory")
    print("3. Create folder")
    print("4. Rename")
    print("5. Delete")
    print("6. Copy")
    print("7. Move")
    print("8. Show information")
    print("9. Exit")

    choice = input("Enter your choice: \n >")
    if choice == "9":
        print("Goodbye!")
        break
    if choice == "1":
        print("Contents:")
        for files in os.listdir(cwd):
            print(files, end=" ")
            if os.path.isdir(os.path.join(cwd, files)):
                print("(folder)")
            else:
                print("(file)")
    if choice == "2":
        new_path = input("Enter new current working directory \n >")
        if os.path.isdir(new_path):
            os.chdir(new_path)
        else:
            print("Invalid directory")
    if choice == '8':
        path = input("Enter file/folder name: \n >")
        if not os.path.exists(path):
            print("Path does not exist")
        else:
            mtime = os.path.getmtime(path)
            time = datetime.fromtimestamp(mtime)
            print(f'file path: \n {os.path.abspath(path)}')
            if os.path.isdir(path):
                print("Folder")
            else:
                print("File")
                print(os.path.getsize(path), "bytes")
            print(f'Last modified: {time.strftime("%Y-%m-%d %H:%M:%S")}')
    if choice == "3":
        new_folder = input("Enter folder name \n >")
        try:
            os.mkdir(new_folder)
            print("folder created successfully")
        except FileExistsError:
            print("Folder already exists")
    if choice == '4':
        file_path = input("Enter the file/folder path \n >")
        if not os.path.exists(file_path):
            print("Path does not exists")
        else:
            new_name = input("Enter new name \n >")
            if new_name == os.path.basename(file_path):
                print("Name already assigned")
            else:
                common_path = os.path.split(file_path)
                extension = os.path.splitext(file_path)
                new_pathway = os.path.join(
                    common_path[0], f"{new_name}{extension[1]}")
                os.rename(file_path, new_pathway)
                print("Name changed successfully")
    if choice == '5':
        pathway = input("Enter a file/folder to delete \n >")
        if os.path.exists(pathway):
            if os.path.isfile(pathway):
                os.remove(pathway)
                print("File deleted successfully")
            else:
                try:
                    os.rmdir(pathway)
                    print("Folder deleted successfully")
                except OSError:
                    print("folder not emply unable to delete")
        else:
            print("path does not exists")
    if choice == '6':
        tocopy = input("Enter the file/folder to copy \n >")
        if not os.path.exists(tocopy):
            print("file/folder does not exists")
        else:
            des = input("Enter the destination path \n >")
            if not os.path.isdir(des):
                print("folder does not exists")
            else:
                where_to_copy = os.path.join(des, os.path.basename(tocopy))
                if os.path.isdir(tocopy):
                    shutil.copytree(tocopy, where_to_copy)
                    print("Folder copied successfully")
                else:
                    shutil.copy2(tocopy, where_to_copy)
                    print("File copied successfully")
    if choice == '7':
        tomove = input("Enter the file/folder to move\n > ")
        if not os.path.exists(tomove):
            print("File/folder does not exist")
        else:
            des = input("Enter the destination folder\n > ")
            if not os.path.isdir(des):
                print("Destination folder does not exist")
            else:
                where_to_move = os.path.join(des, os.path.basename(tomove))
                try:
                    shutil.move(tomove, where_to_move)
                    if os.path.isdir(where_to_move):
                        print("Folder moved successfully")
                    else:
                        print("File moved successfully")
                except Exception as e:
                    print(f"Move failed: {e}")
