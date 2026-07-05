import os
from hash_test import hashing
dic = {}
base_path = input("Enter the file path \n >")
print()
# to get the files in hashed format
for root, dirs, files in os.walk(base_path):
    for file_name in files:
        file_path = os.path.join(root, file_name)
        hashed_data = hashing(file_path)
        if hashed_data in dic:  # saving all the hashed files and its duplicates in a dict
            dic[hashed_data].append(file_path)
        else:
            dic[hashed_data] = [file_path]
no_of_duplicate_groups = 0
no_of_duplicate_files = 0
for keys in dic.keys():  # printing the duplicates group by group along with the no of groups and duplicate files
    if len(dic[keys]) > 1:
        no_of_duplicate_groups += 1
        print(f"Duplicate group {no_of_duplicate_groups}: ")
        for files in dic[keys]:
            print(os.path.basename(files))
            no_of_duplicate_files += 1
        print("\n")

print(
    f'no. of duplicate groups: {no_of_duplicate_groups} \n no of duplicate files: {no_of_duplicate_files}')
