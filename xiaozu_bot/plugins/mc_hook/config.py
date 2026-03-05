from pydantic import BaseModel, field_validator

class Config(BaseModel):
    mc_message_prefix: str="[§d小小卒§r]"