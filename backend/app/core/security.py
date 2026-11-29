from datetime import datetime, timedelta, timezone
import jwt
from app.core.config import SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES

def crear_token(data:dict):
    to_encode  = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES) 
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode,SECRET_KEY,algortihm = ALGORITHM)