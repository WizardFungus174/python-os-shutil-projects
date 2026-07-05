import os
import platform
import shutil
from datetime import datetime
current_time = datetime.now()

os_name = platform.system()
os_release = platform.release()
os_version = platform.version()
machine = platform.machine()
processor = platform.processor()
python_version = platform.python_version()
current_working_directory = os.getcwd()
disk_path = input("Enter a drive")
if not os.path.isdir(disk_path):
    print("drive not found")
    exit()
total, used, free = shutil.disk_usage(disk_path)
print("=" * 40)
print("SYSTEM INFORMATION REPORT")
print("=" * 40)

print(f"Date & Time : {current_time.strftime('%d-%m-%Y %H:%M:%S')}")
print(f"Current Working Directory : {current_working_directory}")
print(f"Python Version : {python_version}")
print(f"Operating System : {os_name}")
print(f"Release : {os_release}")
print(f"Version : {os_version}")
print(f"Machine : {machine}")
print(f"Processor : {processor}")

print()

print(f"Total Storage : {total / (1024 ** 3):.2f} GB")
print(f"Used Storage  : {used / (1024 ** 3):.2f} GB")
print(f"Free Storage  : {free / (1024 ** 3):.2f} GB")
if not os.path.exists("reports"):
    os.makedirs("reports")
file_path = os.path.join(
    "reports", f'system_report_{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.txt')
with open(file_path, "w") as file:
    file.write("=" * 40 + "\n")
    file.write("SYSTEM INFORMATION REPORT\n")
    file.write("=" * 40 + "\n")

    file.write(f"Date & Time : {current_time.strftime('%d-%m-%Y %H:%M:%S')}\n")
    file.write(f"Current Working Directory : {current_working_directory} \n")
    file.write(f"Python Version : {python_version} \n")
    file.write(f"Operating System : {os_name}\n")
    file.write(f"Release : {os_release}\n")
    file.write(f"Version : {os_version}\n")
    file.write(f"Machine : {machine}\n")
    file.write(f"Processor : {processor}\n\n")

    file.write(f"Total Storage : {total / (1024 ** 3):.2f} GB\n")
    file.write(f"Used Storage  : {used / (1024 ** 3):.2f} GB\n")
    file.write(f"Free Storage  : {free / (1024 ** 3):.2f} GB\n")

print("Report saved successfully!")
