from zk import ZK

zk = ZK('203.0.113.10', port=14370, timeout=15, password=0, force_udp=False, ommit_ping=True)
conn = None
try:
    conn = zk.connect()
    print("Connected:", conn.get_serialnumber())
    logs = conn.get_attendance()
    print("Total logs:", len(logs))
    for l in logs[-5:]:
        print(l.user_id, l.timestamp, l.punch)
except Exception as e:
    print("Error:", e)
finally:
    if conn:
        conn.disconnect()
