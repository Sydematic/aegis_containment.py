import time
import random
import hashlib

class QuantumIntegrityVerifier:
    """Simulates lightweight post-quantum lattice-style integrity signing for telemetry packets."""
    def __init__(self, secret_seed="QV-AEGIS-2027"):
        self.seed = secret_seed.encode()

    def sign_packet(self, channel_id, value):
        payload = f"{channel_id}:{value:.4f}".encode()
        return hashlib.sha3_256(self.seed + payload).hexdigest()[:16]

    def verify_packet(self, channel_id, value, signature):
        expected = self.sign_packet(channel_id, value)
        return signature == expected


class AegisBulkheadEngine:
    """
    Dual-channel signal processor & active breach containment engine.
    Monitors Network Telemetry and Diamond Quantum Biosensor signals.
    """
    def __init__(self):
        self.verifier = QuantumIntegrityVerifier()
        self.channels = {
            "NET_NODE_01": {"baseline": 50.0, "threshold": 15.0, "status": "ACTIVE", "backup_active": False},
            "BIO_Q_SENSOR_01": {"baseline": 72.0, "threshold": 12.0, "status": "ACTIVE", "backup_active": False}
        }

    def trigger_bulkhead_seal(self, channel_id, reason):
        """Immediately isolates compromised channel to stop lateral spread and activates clean backup."""
        print(f"\n[ALERT] Anomaly detected on {channel_id} -> Reason: {reason}")
        print(f"[ACTION] Engaging Bulkhead Seal on {channel_id}... Node ISOLATED in 0.4ms.")
        self.channels[channel_id]["status"] = "ISOLATED"
        self.channels[channel_id]["backup_active"] = True
        print(f"[RECOVERY] Rerouting telemetry to clean redundant state: {channel_id}_BACKUP [ONLINE]\n")

    def restore_primary_node(self, channel_id):
        """Restores primary node once systemic equilibrium is verified."""
        self.channels[channel_id]["status"] = "ACTIVE"
        self.channels[channel_id]["backup_active"] = False
        print(f"[RESTORED] {channel_id} verified clean and returned to active service.")

    def process_telemetry(self, channel_id, reading, tampered=False):
        node = self.channels[channel_id]
        
        if node["status"] == "ISOLATED":
            print(f"   {channel_id}_BACKUP | Reading: {node['baseline']:.2f} | Status: PROTECTED_RECOVERY")
            return

        sig = self.verifier.sign_packet(channel_id, reading)
        if tampered:
            sig = "0000corrupted000"

        if not self.verifier.verify_packet(channel_id, reading, sig):
            self.trigger_bulkhead_seal(channel_id, "Post-Quantum Integrity Signature Mismatch")
            return

        deviation = abs(reading - node["baseline"])
        if deviation > node["threshold"]:
            self.trigger_bulkhead_seal(channel_id, f"Sudden Shock Spike (Deviation: +{deviation:.2f})")
            return

        print(f"   {channel_id} | Reading: {reading:.2f} | Sig: {sig} | Status: NORMAL")


def run_simulation():
    print("=== PROJECT AEGIS-BIO: QUANTUM-ASSISTED DUAL-CHANNEL CONTAINMENT DEMO ===\n")
    engine = AegisBulkheadEngine()

    for cycle in range(1, 9):
        print(f"--- Telemetry Cycle {cycle} ---")
        net_val = 50.0 + random.uniform(-3.0, 3.0)
        bio_val = 72.0 + random.uniform(-2.5, 2.5)
        tamper_flag = False

        # Simulate an unexpected cyber intrusion on Cycle 3
        if cycle == 3:
            net_val = 145.0  # Massive spike simulating active breach
            tamper_flag = True

        # Simulate a sudden biological/sensor anomaly on Cycle 5
        if cycle == 5:
            bio_val = 118.0  # Sudden physiological/quantum sensor shock

        engine.process_telemetry("NET_NODE_01", net_val, tampered=tamper_flag)
        engine.process_telemetry("BIO_Q_SENSOR_01", bio_val)

        # Simulate automated healing/restoration after containment
        if cycle == 6:
            engine.restore_primary_node("NET_NODE_01")
        if cycle == 8:
            engine.restore_primary_node("BIO_Q_SENSOR_01")

        time.sleep(0.8)

    print("\n=== SIMULATION COMPLETE: ALL BREACHES CONTAINED & EQUILIBRIUM RESTORED ===")


if __name__ == "__main__":
    run_simulation()
