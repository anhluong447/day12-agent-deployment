import time
import redis
from fastapi import HTTPException
from app.config import settings

# Initialize redis connection
r = redis.from_url(settings.redis_url) if settings.redis_url else None

def check_rate_limit(user_id: str):
    """
    Redis-based Sliding Window Rate Limiter.
    """
    if not r:
        return # Fallback logic when Redis is not configured properly
        
    now = time.time()
    key = f"rate:{user_id}"
    
    pipeline = r.pipeline()
    pipeline.zremrangebyscore(key, 0, now - 60)
    pipeline.zadd(key, {str(now): now})
    pipeline.zcard(key)
    pipeline.expire(key, 60)
    results = pipeline.execute()
    
    count = results[2]
    if count > settings.rate_limit_per_minute:
        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded: {settings.rate_limit_per_minute} req/min",
            headers={"Retry-After": "60"},
        )
