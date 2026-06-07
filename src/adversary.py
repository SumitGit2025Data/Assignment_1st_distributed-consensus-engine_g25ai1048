 #adversary.py
import random
from network import Network
from config import HOST,NODES
class Adversary:
    def __init__(self,node_id=5):
        self.node_id=node_id
    def send_fake_transaction(self):
        victims=list(NODES.keys())
        for nid in victims:
            if nid==self.node_id:
                continue
            amount=random.choice([100,500,999])
            msg={
                "type":"BYZANTINE",
                "from":self.node_id,
                "transaction":{
                    "from":"Alice",
                    "to":"Bob",
                    "amount":amount
                }
            }
            Network.send(HOST,NODES[nid],msg)
            print(f"Fake transaction sent to Node {nid}: {amount}")
if __name__=="__main__":
    adv=Adversary()
    adv.send_fake_transaction()