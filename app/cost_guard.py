from datetime import datetime
import redis
from fastapi import HTTPException
from app.config import settings

r = redis.from_url(settings.redis_url) if settings.redis_url else None

def check_budget(user_id: str, estimated_cost: float) -> bool:
    if not r:
        return True # Fallback if Redis is missing
        
    month_key = datetime.now().strftime("%Y-%m")
    key = f"budget:{user_id}:{month_key}"
    
    current = float(r.get(key) or 0)
    if current + estimated_cost > settings.monthly_budget_usd:
        return False
    
    r.incrbyfloat(key, estimated_cost)
    r.expire(key, 32 * 24 * 3600)  # 32 days
    return True

def check_and_record_cost(user_id: str, input_tokens: int, output_tokens: int):
    cost = (input_tokens / 1000) * 0.00015 + (output_tokens / 1000) * 0.0006
    if not check_budget(user_id, cost):
         raise HTTPException(status_code=503, detail="Monthly budget exhausted.")

def get_current_cost(user_id: str) -> float:
    if not r:
        return 0.0
    month_key = datetime.now().strftime("%Y-%m")
    key = f"budget:{user_id}:{month_key}"
    return float(r.get(key) or 0)
