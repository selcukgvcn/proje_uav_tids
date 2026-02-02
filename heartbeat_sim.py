from pymavlink import mavutil
import time

MASTER = "udpout:127.0.0.1:14550"
HZ = 5

m = mavutil.mavlink_connection(MASTER)
period = 1.0 / HZ

print(f"[+] Heartbeat simulator started: {HZ} Hz -> {MASTER}")

while True:
    m.mav.heartbeat_send(
        mavutil.mavlink.MAV_TYPE_QUADROTOR,
        mavutil.mavlink.MAV_AUTOPILOT_ARDUPILOTMEGA,
        0, 0, 0
    )
    time.sleep(period)
