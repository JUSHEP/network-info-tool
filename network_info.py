import socket
import uuid
import platform
import psutil
from colorama import Fore, Style, init

init(autoreset=True)

BANNER = f"""
{Fore.CYAN}
███╗   ██╗███████╗████████╗██╗    ██╗ ██████╗ ██████╗ ██╗  ██╗
████╗  ██║██╔════╝╚══██╔══╝██║    ██║██╔═══██╗██╔══██╗██║ ██╔╝
██╔██╗ ██║█████╗     ██║   ██║ █╗ ██║██║   ██║██████╔╝█████╔╝
██║╚██╗██║██╔══╝     ██║   ██║███╗██║██║   ██║██╔══██╗██╔═██╗
██║ ╚████║███████╗   ██║   ╚███╔███╔╝╚██████╔╝██║  ██║██║  ██╗
╚═╝  ╚═══╝╚══════╝   ╚═╝    ╚══╝╚══╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝
"""

print(BANNER)

hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)
mac = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff)
                for elements in range(0, 8*6, 8)][::-1])

system = platform.system()
release = platform.release()
processor = platform.processor()

print(f"{Fore.GREEN}[+] Hostname: {hostname}")
print(f"{Fore.GREEN}[+] Local IP: {local_ip}")
print(f"{Fore.GREEN}[+] MAC Address: {mac}")
print(f"{Fore.GREEN}[+] Operating System: {system} {release}")
print(f"{Fore.GREEN}[+] Processor: {processor}")

print(f"\n{Fore.CYAN}Network Interfaces:\n")

interfaces = psutil.net_if_addrs()

for interface_name, interface_addresses in interfaces.items():
    print(f"{Fore.YELLOW}Interface: {interface_name}")

    for address in interface_addresses:
        print(f"  {Fore.WHITE}{address.address}")

    print()
    
print(Style.RESET_ALL)