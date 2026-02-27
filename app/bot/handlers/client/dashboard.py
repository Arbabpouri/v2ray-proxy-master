from typing import Dict, Optional, Type
from telethon import events
from telethon.custom import Message
from app.constants.text_common import Messages
from app.infrastructure.db.models.enum import OperatorsEnum
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.services.user_service import user_service
from app.bot.keyboards.commands import Commands
from app.bot.keyboards import user_panel as user_panel_keyboards
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.infrastructure.logging.logger import get_logger


logger = get_logger(__file__)


async def user_dashboard(event: Message) -> None:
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
                    "class": user_panel_keyboards.ChangeOperatorKeyboard,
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


async def change_operator(event: events.CallbackQuery.Event)-> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            message = "Default Text"
            buttons = user_panel_keyboards.UserPanelKeyboard.buttons()
            
            await user_service.delete_user_cache(
                telegram_user_id=event.sender_id
            )
            data_parsed = user_panel_keyboards.ChangeOperatorKeyboard.parse_data(data=event.data)
            
            if not data_parsed:
                message = _(Messages.INVALID_COMMAND)
                await event.delete()
                return
            
            action, payload = data_parsed
            payload: user_panel_keyboards.ChangeOperatorKeyboard.Kwargs
            
            if (
                action == user_panel_keyboards.ChangeOperatorKeyboard.Actions.CHANGE and 
                payload and 
                payload.opname and
                payload.opname in OperatorsEnum.__members__.keys(),
            ):
                updated = await user_service.update_user(
                    telegram_user_id=event.sender_id,
                    operator=OperatorsEnum.__members__.get(payload.opname)
                )
                if updated:
                    message = _("✅ You Operator updated to: %(operator)s") % {"operator": updated.operator.value}
                else:
                    message = _(Messages.ERROR_IN_PROCESSING)
                
                await event.delete()
                return
            
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = None
            logger.error("Error in vpn react handler.", exc_info=e)
        finally:    
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation 
