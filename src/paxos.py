# paxos.py
from network import Network
from config import HOST,NODES
class Paxos:
    def __init__(self,node):
        self.node=node
        self.proposal_number=0
        self.promises=set()
        self.accepted=set()
    def propose(self,transaction):
        self.proposal_number+=1
        proposal={
            "type":"PREPARE",
            "proposal":self.proposal_number,
            "transaction":transaction,
            "from":self.node.node_id
        }
        for nid,port in NODES.items():
            if nid!=self.node.node_id:
                Network.send(HOST,port,proposal)
    def handle_prepare(self,msg):
        reply={
            "type":"PROMISE",
            "proposal":msg["proposal"],
            "from":self.node.node_id
        }
        Network.send(HOST,NODES[msg["from"]],reply)
    def handle_promise(self,msg):
        self.promises.add(msg["from"])
        majority=(len(NODES)//2)+1
        if len(self.promises)>=majority:
            accept={
                "type":"ACCEPT",
                "proposal":self.proposal_number,
                "transaction":"pending",
                "from":self.node.node_id
            }
            for nid,port in NODES.items():
                if nid!=self.node.node_id:
                    Network.send(HOST,port,accept)
    def handle_accept(self,msg):
        reply={
            "type":"ACCEPTED",
            "proposal":msg["proposal"],
            "from":self.node.node_id
        }
        Network.send(HOST,NODES[msg["from"]],reply)
    def handle_accepted(self,msg):
        self.accepted.add(msg["from"])
        majority=(len(NODES)//2)+1
        if len(self.accepted)>=majority:
            print("Consensus reached")
            self.node.ledger.append({
                "proposal":self.proposal_number
            })