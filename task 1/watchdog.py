import platform, datetime, socket, subprocess

os_system = platform.system()

lm, w = 0, 0
if os_system == "Windows":
    w = 1
else:
    lm = 1

def ping():
    if w == 1:
        command = "ping -n 5 google.com"
    else:
        command = "ping -c 5 google.com"

    run = subprocess.run(command, capture_output=True, text=True, timeout=30)
    return run.stdout

now = datetime.datetime.now()

log = ""
log += f"[*] Network Watchdog Initiated [{now}]\n\n"
log += ping() + "\n"
log += f"[*] Resolved IP Address of nitrkl.ac.in [{datetime.datetime.now()}]: {socket.gethostbyname('nitrkl.ac.in')}\n"
log += f"[*] Watchdog completed [{datetime.datetime.now()}]\n"

with open("watchdog_log.txt", "a") as f:
    f.write(log + "\n")

print(log)
print("Log written to watchdog-log.txt")
