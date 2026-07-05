import os


def same_name_check(name1, name2):
    if name1 == name2:
        return True
    return False


def main():
    folder_path = input("Enter a folder path \n >")
    if not os.path.isdir(folder_path):
        print("Invalid folder")
        exit()
    print("Folder is valid")
    rename = input("Enter the name you wanna use \n >")
    count = 1
    for files in os.listdir(folder_path):
        if not os.path.isdir(os.path.join(folder_path, files)):
            extension = os.path.splitext(files)
            if not same_name_check(files, f"{rename}_{count}{extension[1]}"):
                print(f"{files} -> {rename}_{count}{extension[1]}")
            count += 1
    confirmation = input("Press Yes to continue \n >").lower()
    count = 1
    if confirmation == "yes":
        for files in os.listdir(folder_path):
            if not os.path.isdir(os.path.join(folder_path, files)):
                extension = os.path.splitext(files)
                if not same_name_check(files, f"{rename}_{count}{extension[1]}"):
                    os.rename(os.path.join(folder_path, files),
                              os.path.join(folder_path, f"{rename}_{count}{extension[1]}"))
                count += 1
        print("renaming done successfully")
    else:
        print("Permission to rename denied")


if __name__ == "__main__":
    main()
