import psutil
import socket
import platform
import os
from datetime import datetime

def system_info():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("----------------------------------------")
    print(" SYSTEMVERKTØY - Din Maskin")
    print("----------------------------------------")

    print(f"Operativsystem: {platform.system()} {platform.release()}")
    print(f"Maskin: {platform.node()}")
    print(f"Prosessor: {platform.processor()}")
    print(f"Dato/tid: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
    print("----------------------------------------")

    print(f"CPU-bruk: {psutil.cpu_percent(interval=1)}%")
    memory = psutil.virtual_memory()
    print(f"Minnebruk: {memory.percent}%")
    disk = psutil.disk_usage('/')
    print(f"Diskbruk: {disk.percent}%")

    try:
        ip = socket.gethostbyname(socket.gethostname())
        print(f"IP-adresse: {ip}")
    except:
        print("IP-adresse: Ikke tilgjengelig")

    print("----------------------------------------")
    print("Trykk [R] for å oppdatere, [Q] for å avslutte")

while True:
    system_info()
    valg = input("Velg: ").lower()
    if valg == 'q':
        print("Avslutter...")
        break
