import time
from nonebot.adapters.discord import MessageEvent, Bot, MessageEvent, MessageSegment, Message, GuildMessageCreateEvent
from nonebot.adapters.discord.exception import NetworkError
from nonebot.matcher import Matcher
from nonebot import logger

async def try_send_message(handler:Matcher,message:str|Message,**kwargs):
    success=0
    tries=0
    while (not success) and tries<30:
        try:
            await handler.send(message,**kwargs)
            success=1
        except NetworkError as e:
            logger.error(f"Network error, tried {tries} times: ",e)
            time.sleep(5+2*tries)
            tries=tries+1
            
            
def loadFile(file:str):
    with open(file,'rb') as f:
        return f.read()
