# leader.py
class LeaderElection:
    def __init__(self, node):
        self.node = node
    def elect(self):
        alive=[nid for nid,state in self.node.cluster_state.items() if state["alive"]]
        if not alive:
            return None
        new_leader=max(alive)
        self.node.current_leader=new_leader
        self.node.leader=(new_leader==self.node.node_id)
        print(f"[Node {self.node.node_id}] Leader => Node {new_leader}")
        return new_leader
    def leader_failed(self):
        print(f"[Node {self.node.node_id}] Leader timeout detected")
        return self.elect(