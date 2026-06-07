import socket
import threading
import json
import sys

from config import *

class Node:

    def __init__(self,node_id):

        self.node_id=node_id

        self.port=NODES[node_id]

        self.leader=False

        self.current_leader=None

        self.ledger=[]

    def server(self):

        s=socket.socket()

        s.bind((HOST,self.port))

        s.listen()

        print(f"Node {self.node_id} listening on {self.port}")

        while True:

            conn,addr=s.accept()

            data=conn.recv(4096)

            if data:

                msg=json.loads(data.decode())

                print(f"Node {self.node_id} received:",msg)

            conn.close()

    def run(self):

        threading.Thread(target=self.server).start()

        print(f"Node {self.node_id} started")

        while True:

            pass


if __name__=="__main__":

    node=Node(int(sys.argv[1]))

    node.run()