from scanner import scan_target
from logger import save_log
from system_info import get_system_info

running = True

while running:
    print("\n===== SecureScanX =====\n")
    print("1. Scan Target")
    print("2. System Information")
    print("3. Exit")

    choice = input("\nEnter choice: ")

    if choice == "1":

        target = input("Enter Target IP:")

        scan_target(target)

        save_log(f"Scanned Target: {target}")

    elif choice == "2":

        get_system_info()
    
    elif choice == "3":

        print("\nExiting SecureScanX...")
        
        running = False

    else:
        
        print("\nInvalid Choice")