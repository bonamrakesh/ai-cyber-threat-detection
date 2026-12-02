import numpy as np
import pandas as pd

def generate_demo_traffic(rows=250, seed=42):
    rng = np.random.default_rng(seed)
    suspicious = rng.random(rows) < 0.18
    duration = rng.lognormal(10.5, 1.0, rows)
    packet_length = rng.normal(700, 250, rows).clip(40, 5000)
    flow_bytes = duration * rng.uniform(.01, .2, rows)
    flow_packets = rng.integers(1, 1500, rows)
    duration[suspicious] *= rng.uniform(3, 12, suspicious.sum())
    packet_length[suspicious] *= rng.uniform(1.2, 3, suspicious.sum())
    return pd.DataFrame({
        "Flow Duration": duration.astype(float),
        "Total Fwd Packets": flow_packets,
        "Total Backward Packets": rng.integers(1, 900, rows),
        "Total Length of Fwd Packets": flow_bytes,
        "Fwd Packet Length Mean": packet_length,
        "Flow Bytes/s": flow_bytes / np.maximum(duration, 1) * 1e6,
        "Flow Packets/s": flow_packets / np.maximum(duration, 1) * 1e6,
        "Destination Port": rng.choice([80, 443, 53, 22, 8080, 3389], rows),
        "Protocol": rng.choice([6, 17,  icmp_value()], rows),
    })

def icmp_value():
    return 1
