import socket
import json

class Network:

    @staticmethod
    def send(host,port,message):

        try:

            s=socket.socket()

            s.connect((host,port))

            s.send(json.dumps(message).encode())

            s.close()

        except:

            pass