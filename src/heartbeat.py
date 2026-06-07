import threading
import time
from config import HEARTBEAT_INTERVAL, HEARTBEAT_TIMEOUT
class HeartbeatManager:
    def __init__(self,node):
        self.node=node
        self.last_seen=time.time()
    def sender(self):
        while True:
            if self.node.leader:
                print(f"[Leader {self.node.node_id}] HEARTBEAT")
            time.sleep(HEARTBEAT_INTERVAL)
    def monitor(self):
        while True:
            if (not self.node.leader and
                time.time()-self.last_seen>HEARTBEAT_TIMEOUT):
                self.node.election.leader_failed()
                self.last_seen=time.time()
            time.sleep(1)
    def start(self):
        threading.Thread(target=self.sender,daemon=True).start()
        threading.Thread(target=self.monitor,daemon=True).start()