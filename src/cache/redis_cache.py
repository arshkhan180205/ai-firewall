import redis
import hashlib
import pickle

class RedisCache:
    def __init__(self, host='localhost', port=6379, db=0, default_ttl=60):
        self.client = redis.Redis(host=host, port=port, db=db, decode_responses=False)
        self.default_ttl = default_ttl

    def get(self, key):
        val = self.client.get(key)
        if val:
            return pickle.loads(val)
        return None

    def set(self, key, value, ttl=None):
        if ttl is None:
            ttl = self.default_ttl
        self.client.setex(key, ttl, pickle.dumps(value))

    def key_from_text(self, text, detector_name):
        hash_obj = hashlib.sha256(text.encode())
        return f"{detector_name}:{hash_obj.hexdigest()}"
