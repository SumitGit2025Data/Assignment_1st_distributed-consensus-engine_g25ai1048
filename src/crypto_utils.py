 #crypto_utils.py

import hashlib
import hmac
SECRET_KEY=b"distributed-secret"
def sign_message(message:str)->str:
    return hmac.new(SECRET_KEY,message.encode(),
                    hashlib.sha256).hexdigest()
def verify_message(message:str,signature:str)->bool:
    expected=sign_message(message)
    return hmac.compare_digest(expected,signature)