from redis import Redis
import hashlib

REDIS_URL = "redis://localhost:6379/0"
REDIS_CLIENT = Redis.from_url(REDIS_URL, decode_responses = True)

def make_cache_key(question):
    normalize = " ".join(question.split()).lower().rstrip("?#*.!,")
    digest = hashlib.sha256(normalize.encode("utf-8")).hexdigest()
    return digest

def get_cached_key(key):
    return REDIS_CLIENT.get(key)

def set_cached_key(key, answer):
    REDIS_CLIENT.set(name=key, value=answer)