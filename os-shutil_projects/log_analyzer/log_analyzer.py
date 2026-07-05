def main():
    base_path = input("Enter pathway \n >")
    with open(base_path, "r") as file:
        INFO = 0
        WARNING = 0
        ERROR = 0
        TOTAL = 0

        def startcheck(line, starting):
            if line.startswith(starting):
                return 1
            return 0
        for line in file:
            INFO += startcheck(line, "INFO")
            WARNING += startcheck(line, "WARNING")
            ERROR += startcheck(line, "ERROR")
            TOTAL += 1
        print(
            f" TOTAL : {TOTAL} \n INFO : {INFO} \n WARNING : {WARNING} \n ERROR : {ERROR}")
        log_print = input("Which logs do you want to see? \n >")
        found = True
    with open(base_path, "r") as file:
        for line in file:
            if line.startswith(log_print.upper()):
                print(line, end="")
                found = False
    if found:
        print(f"No {log_print} log files found")


if __name__ == "__main__":
    main()
