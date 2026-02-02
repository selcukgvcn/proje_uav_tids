
import time
from collections import deque
from scapy.all import sniff, UDP
import threading

PORT = 14551
WINDOW = 1
BLACKOUT = 3

packet_times = deque()
last_packet = time.time()
baseline = None
samples = []

print("[+] IDS started")
print("[+] Learning baseline...")

def on_packet(pkt):
    global last_packet, baseline

    now = time.time()
    last_packet = now
    packet_times.append(now)

    while packet_times and now - packet_times[0] > WINDOW:
        packet_times.popleft()

    pps = len(packet_times)

    if baseline is None:
        samples.append(pps)
        if len(samples) >= 5:
            baseline = sum(samples) / len(samples)
            print(f"[BASELINE] PPS ≈ {baseline:.1f}")
            print("[IDS] Monitoring...\n")

def watchdog():
    global last_packet
    while True:
        if baseline is not None and time.time() - last_packet > BLACKOUT:
            print("[ALERT] Telemetry blackout!")
            last_packet = time.time()
        time.sleep(0.2)

threading.Thread(target=watchdog, daemon=True).start()

sniff(
    iface="lo",
    filter=f"udp and dst port {PORT}",
    prn=on_packet,
    store=False
)

