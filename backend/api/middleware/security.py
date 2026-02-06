from cryptography.fernet import Fernet
import base64
import json
from typing import Any, Dict
from config import settings

class DataEncryptor:
    def __init__(self):
        self.key = base64.urlsafe_b64decode(settings.ENCRYPTION_KEY.encode())
        self.cipher_suite = Fernet(settings.ENCRYPTION_KEY)
    
    def encrypt_data(self, data: Dict[str, Any]) -> str:
        """Encrypt sensitive financial data"""
        json_data = json.dumps(data)
        encrypted_data = self.cipher_suite.encrypt(json_data.encode())
        return encrypted_data.decode()
    
    def decrypt_data(self, encrypted_data: str) -> Dict[str, Any]:
        """Decrypt encrypted data"""
        decrypted_data = self.cipher_suite.decrypt(encrypted_data.encode())
        return json.loads(decrypted_data.decode())

def encrypt_data(data: Dict[str, Any]) -> str:
    encryptor = DataEncryptor()
    return encryptor.encrypt_data(data)

def decrypt_data(encrypted_data: str) -> Dict[str, Any]:
    encryptor = DataEncryptor()
    return encryptor.decrypt_data(encrypted_data)