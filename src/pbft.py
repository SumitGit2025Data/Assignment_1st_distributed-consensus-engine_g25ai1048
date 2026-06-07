
# pbft.py
from network import Network
from config import HOST,NODES
class PBFT:
 def __init__(self,node):
    self.node=node
    self.prepare_votes={}
    self.commit_votes={}
    def pre_prepare(self,transaction):
        msg={
        "type":"PRE_PREPARE",
        "transaction":transaction,
        "from":self.node.node_id
        }
    for nid,port in NODES.items():
        if nid!=self.node.node_id:
            Network.send(HOST,port,msg)

 def handle_pre_prepare(self,msg):
    prepare={
    "type":"PREPARE",
    "transaction":msg["transaction"],
    "from":self.node.node_id
    }
    Network.send(HOST,NODES[msg["from"]],prepare)
    def handle_prepare(self,msg):
        tx=str(msg["transaction"])
        self.prepare_votes.setdefault(tx,set()).add(msg["from"])
        f=1
        if len(self.prepare_votes[tx])>=2*f+1:
            commit={
            "type":"COMMIT",
            "transaction":msg["transaction"],
            "from":self.node.node_id
            }
        for nid,port in NODES.items():
            if nid!=self.node.node_id:
                Network.send(HOST,port,commit)
                def handle_commit(self,msg):
                    tx=str(msg["transaction"])
                    self.commit_votes.setdefault(tx,set()).add(msg["from"])
                    f=1A
        if len(self.commit_votes[tx])>=2*f+1:
            print("PBFT consensus reached")
            self.node.ledger.append(msg["transaction"])