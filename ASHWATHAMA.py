from pyfiglet import figlet_format
from colorama import Fore, Style
import os

print(Fore.RED + figlet_format("ASHWATHAMA"))
print(Fore.RED + "[*] Created by Vizz\n" + Style.RESET_ALL)

def parse_android_dump():
    print(Fore.YELLOW + "[*] Extracting installed apps from device..." + Style.RESET_ALL)
    os.system("adb shell pm list packages -f")

parse_android_dump()