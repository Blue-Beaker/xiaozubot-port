from pydantic import BaseModel


class Config(BaseModel):
    """Plugin Config Here"""

    REDIS_HOST:str='localhost'
    REDIS_PORT:int=6379
    
    ZHUA_COOLDOWN:int=300