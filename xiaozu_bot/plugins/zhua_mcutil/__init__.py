from nonebot.plugin import PluginMetadata
from nonebot.adapters.minecraft import BaseChatEvent
from nonebot.adapters.minecraft import MessageSegment as MCMessageSegment
from nonebot.adapters.minecraft.models import HoverEvent as MCHoverEvent
import mc_util

from .config import Config

__plugin_meta__ = PluginMetadata(
    name="zhua_mcutil",
    description="",
    usage="",
    config=Config,
)

def image_to_mc_text(text: str, image_path: str) -> MCMessageSegment:
    
    message=MCMessageSegment.text(text,hover_event=MCHoverEvent(action="show_text",contents=mc_util.image_to_mc_text(image_path)))
    # Support older versions of Minecraft that don't have the "contents" field in hover events
    message.data["hoverEvent"]["value"]=message.data["hoverEvent"]["contents"]
    
    return message