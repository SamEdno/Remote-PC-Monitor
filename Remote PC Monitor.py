# monitor.py

import psutil
import time
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

while True:
    clear()

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print("=== SYSTEM MONITOR ===")
    print(f"CPU Usage : {cpu}%")
    print(f"RAM Usage : {ram}%")
    print(f"Disk Usage: {disk}%")

    print("\nTop Processes:")
    
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            processes.append(proc.info)
        except:
            pass

    processes = sorted(
        processes,
        key=lambda x: x['memory_percent'],
        reverse=True
    )

    for p in processes[:5]:
        print(
            f"{p['name']} "
            f"(PID {p['pid']}) "
            f"- {p['memory_percent']:.2f}% RAM"
        )

    time.sleep(2)