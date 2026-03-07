from pydantic import BaseModel


class Config(BaseModel):
    """Plugin Config Here"""

    redis_host:str='localhost'
    redis_port:int=6379
    
    zhua_cooldown:int=300