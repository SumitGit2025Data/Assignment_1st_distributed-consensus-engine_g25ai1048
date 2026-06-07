from network import Network
from config import *

transaction={

    "type":"transaction",

    "from":"Alice",

    "to":"Bob",

    "amount":100

}

Network.send(

    HOST,

    NODES[1],

    transaction

)

print("Transaction Sent")