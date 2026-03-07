from pydantic import BaseModel


class Config(BaseModel):
    SAY_REQUEST_URL:str="http://192.168.31.206:23456/voice/gpt-sovits?id=0&preset=default2&text={$text}"
    
    REDIS_HOST:str='localhost'
    REDIS_PORT:int=6379