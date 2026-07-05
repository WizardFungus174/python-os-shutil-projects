import os
import shutil
base_path = input("Enter the path of folder to organize")

categories = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"],
    "Documents": [".txt", ".pdf", ".docx"],
    "Programs": [".exe"],

}


def create_folders():
    names = categories.keys()
    for filenames in names:
        if not os.path.exists(os.path.join(base_path, filenames)):
            os.mkdir(os.path.join(base_path, filenames))


if (os.path.isdir(base_path)):

    files = os.listdir(base_path)
    create_folders()
    for filenames in files:
        extension = os.path.splitext(filenames)

        if not os.path.isdir(os.path.join(base_path, filenames)):
            for category in categories:

                if extension[1] in categories[category]:
                    print(f"{extension[0]} is {category}")
                    shutil.move(
                        os.path.join(base_path, filenames), os.path.join(base_path, category, filenames))

else:
    print("Invalid path")
