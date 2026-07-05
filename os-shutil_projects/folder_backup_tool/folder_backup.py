import os
import shutil
import datetime


def validation(file, name):
    if os.path.isdir(file):
        print(f"{name} folder is valid")
    else:
        print(f"Invalid {name} folder ")
        exit()


def main():
    source = input("Enter the source folder: ")
    destination = input("Enter the destination folder: ")
    validation(source, "Source")
    validation(destination, "Destination")
    current_time = datetime.datetime.now()
    time_stamp = current_time.strftime("%Y-%m-%d_%H-%M-%S-%f")
    folder_name = os.path.basename(source)
    backup_folder = f"{folder_name}_{time_stamp}"
    backup_path = os.path.join(destination, backup_folder)
    try:
        shutil.copytree(source, backup_path)
        print(f"Backup created: {backup_folder}")
    except Exception as e:
        print(f"Backup failed: {e}")


if __name__ == "__main__":
    main()
