from typing import Dict, Optional, Type
from telethon import events, types
from telethon.custom import Message
from app.constants.text_common import Messages
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.services.user_service import user_service
from app.services.vpn_service import vpn_service
from app.services.vpn_rating_service import vpn_rating_service
from app.bot.keyboards.commands import Commands
from app.bot.keyboards import user_panel as user_panel_keyboards
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.infrastructure.logging.logger import get_logger
from app.infrastructure.db.models.enum import VpnTypeEnum

logger = get_logger(__file__)


async def user_dashboard(event: Message):
    async with async_translate(user_id=event.sender_id):
        try:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _("Hi, Welcome to this panel")
            buttons = None
                
            # Default to main dashboard if no specific panel is found, if key is button with type text, use _(button_text) to translate it, if key is class, use it to get buttons
            USER_PANELS: Dict[str, Dict[str, str | Type[KeyboardTextBase | KeyboardCallbackBase] | None]] = {
                Commands.CMD_START: {
                    "class": user_panel_keyboards.UserPanelKeyboard,
                    "text": _(Messages.START_TEXT),
                },
                _(user_panel_keyboards.UserPanelKeyboard.Texts.CHANGE_OPERATOR): {
                    "class": user_panel_keyboards.ChangeOpratorKeyboard,
                    "text": _(Messages.CHANGE_OPERATOR),
                },
            }
            
            command = event.message.message
            if panel_info := USER_PANELS.get(command):
                panel_class: Optional[Type[KeyboardTextBase | KeyboardCallbackBase]] = panel_info.get("class")
                message: str = panel_info.get("text", message)
                buttons = panel_class.buttons() if panel_class else buttons
                
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = None
            logger.error("Error in user dashboard.", exc_info=e)
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation  


async def get_vpn(event:Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            message = "Default Text"
            buttons = user_panel_keyboards.UserPanelKeyboard.buttons()
            vpn = None
            
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            
            text: str = str(event.message.message)
            
            VPN_TYPES: Dict[str, VpnTypeEnum] = {
                _(user_panel_keyboards.UserPanelKeyboard.Texts.GET_PROXY): VpnTypeEnum.PROXY,
                _(user_panel_keyboards.UserPanelKeyboard.Texts.GET_V2RAY): VpnTypeEnum.V2RAY,
                _(user_panel_keyboards.UserPanelKeyboard.Texts.GET_NAPSTERNET): VpnTypeEnum.NAPSTERNET,
            }
            
            vpn_type = VPN_TYPES.get(text)
            
            if not vpn_type:
                messgae = _(Messages.ERROR_IN_PROCESSING)
                return
            
            user_exist = await user_service.get_user(
                telegram_user_id=event.sender_id
            )

            if not user_exist:
                message = _(Messages.ERROR_IN_PROCESSING),
                return
            
            elif not user_exist.operator:
                message = _(Messages.CHANGE_OPERATOR)
                buttons = user_panel_keyboards.ChangeOpratorKeyboard.buttons()
                return
            
            vpn_info = await vpn_service.get_random_vpn(
                vpn_type=vpn_type,
                operator=user_exist.operator
            )
            
            if not vpn_info:
                message = _(
                    "<b>❌ Sorry!</b>\n"
                    "Unfortunately, <b>no results</b> were found for this operator.\n"
                    "🙏 We apologize for the inconvenience.\n"
                    "<b>👉 Please try another option.</b>"
                )
                return
            
            vpn: types.Message | None = await bot.get_messages(
                vpn_info.chat_id,
                ids=vpn_info.message_id
            )
                
            if not vpn:
                message = _(
                    "<b>⚠️ Delivery Failed</b>\n"
                    "An error occurred while sending the service.\n"
                    "Please try again later."
                )
                return
            
            vpn_rating_total = await vpn_rating_service.get_records_count()
            
            if vpn_rating_total > 10:
                vpn_rating_is_connected: int = await vpn_rating_service.get_records_count(is_connected=True)
                rating = int(vpn_rating_service / vpn_rating_total * 100)
                rating_message = _("")
            else:
                rating_message = _("")
            
            vpn.message = "\n\n".join[vpn.message, rating_message]
            
            
            
            message = vpn
            # buttons = user_panel_keyboards.SendPoolToVpn.buttons()
            
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = None
            logger.error("Error in get vpn handler.", exc_info=e)
        finally:    
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation  
