def save_log(message):
    with open("scan_log.txt","a") as file:
        file.write(message + "\n")