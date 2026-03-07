from nonebot import get_plugin_config
from nonebot.plugin import PluginMetadata
# from nonebot.adapters.onebot.v11 import MessageSegment
# from nonebot.adapters.onebot.v11 import PrivateMessageEvent
# from nonebot.adapters.onebot.v11 import Message, GroupMessageEvent
from nonebot.adapters.discord import MessageEvent, Bot, MessageEvent, MessageSegment, Message, GuildMessageCreateEvent
from nonebot.params import CommandArg
from nonebot import on_command,logger
from nonebot.rule import Rule
from typing import Union
from nonebot.permission import SUPERUSER
from nonebot import require,get_driver
import redis
import requests
import base64
from pathlib import Path
import os

from .config import Config
msg = require("zhua_api").msg_api()

__plugin_meta__ = PluginMetadata(
    name="say",
    description="",
    usage="",
    config=Config,
)

# def json_group_audio(group_id: int, path: str) -> set:
#     return {
#         'group_id': group_id,
#         'message': [{
#             'type': 'record',
#             'data': {
#                 'file': path
#                     }
#         }]}

# def json_private_audio(user_id: int, path: str) -> set:
#     return {
#         'user_id': user_id,
#         'message': [{
#             'type': 'record',
#             'data': {
#                 'file': path
#                     }
#         }]}

plugin_config = get_plugin_config(Config)
r = redis.Redis(host=plugin_config.redis_host, port=plugin_config.redis_port, decode_responses=True)

# logger.info(get_driver().config)
# logger.info(plugin_config.__dict__)

say = on_command("say")
say_on = on_command("say_on",permission=SUPERUSER)
say_off = on_command("say_off",permission=SUPERUSER)


class Cansay:
    @classmethod
    def set_enabled(cls, enable:bool):
        r.set(f"say_enabled",int(enable))
    
    @classmethod
    def is_enabled(cls):
        return bool(r.get("say_enabled"))
    
@say.handle()
async def _(event: MessageEvent, arg: Message = CommandArg()):
    if not Cansay.is_enabled():
        await say.finish("say功能目前不开放哦QAQ")
    text = str(arg)
    if len(text) == 0:
        await say.finish("你得在say后面加点东西……")
    if len(text) > 1000:
        await msg.emoji_like(event.message_id,"424")
        await say.finish("请善待小小卒！")
    res = requests.get(plugin_config.say_request_url.replace("{$text}",text))
    if res.status_code != 200:
        await say.finish()
        
    content_disposition = res.headers.get('Content-Disposition')

    if content_disposition:
        # 解析文件名
        file_name = content_disposition.split('filename=')[1]
        file_name = file_name.strip('\'"')
    else:
        file_name = "say.wav"
        
    await say.send(Message().append(MessageSegment.attachment(file_name,None,res.content)))
    # b6 = base64.b64encode(res.content)
    # b6 = "base64://" + b6.decode('utf-8')
    
    # if isinstance(event,GroupMessageEvent):
    #     requests.post('http://localhost:3000/send_group_msg', json = json_group_audio(event.group_id,b6))
    # else:
    #     requests.post('http://localhost:3000/send_private_msg', json = json_private_audio(event.user_id,b6))
    # os.remove(path)
    await say.finish()

@say_on.handle()
async def _():
    Cansay.set_enabled(True)
    await say_on.finish("say功能已启用！")

@say_off.handle()
async def _():
    Cansay.set_enabled(False)
    await say_off.finish("say功能已关闭！")