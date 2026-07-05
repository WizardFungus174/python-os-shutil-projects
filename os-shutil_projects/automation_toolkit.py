from Batch_file_renamer import file_renamer
from folder_backup_tool import folder_backup
from log_analyzer import log_analyzer


def rename_tool():
    file_renamer.main()


def backup_folder():
    folder_backup.main()


def analyze_log_file():
    log_analyzer.main()


while True:
    print('='*10, "Automation Toolkit", "="*10)
    print('''
    1.Rename files
    2.Backup folder
    3.Analyze log file
    4.Exit
    ''')
    choice = input('Enter choice \n >')
    if choice == "1":
        rename_tool()
    elif choice == "2":
        backup_folder()
    elif choice == "3":
        analyze_log_file()
    elif choice == "4":
        print("GoodBye!")
        break
    else:
        print("Invalid choice")
