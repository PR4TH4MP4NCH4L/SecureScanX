import platform

def get_system_info():
    print("\n===== SYSTEM INFO =====\n")
    print("Operating System:",platform.system())
    print("OS Version:",platform.release())
    print("Processor:",platform.processor())