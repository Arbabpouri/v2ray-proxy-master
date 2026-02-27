from typing import Dict, Optional, Type
from telethon import events
from telethon.custom import Message
from app.constants.text_common import Messages, ButtonsTexts
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.services.user_service import user_service
from app.bot.keyboards.commands import Commands
from app.bot.keyboards import admin_panel as admin_panel_keyboards
from app.bot.keyboards import user_panel as user_panel_keyboards
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.infrastructure.logging.logger import get_logger


logger = get_logger(__file__)


async def admin_back_handlers(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
        
            message = _("Hi, Welcome to this panel")
            buttons = None
            
            # Define a mapping of commands to their corresponding panel classes and texts, use _() for translation
            BACKS: Dict[str, Dict[str, str | Type[KeyboardTextBase | KeyboardCallbackBase] | None]] = {
                _(admin_panel_keyboards.BackToAdminManagementKeyboard.Texts.BACK_TO_ADMIN_MANAGEMENT): {
                    "class": admin_panel_keyboards.AdminManagementKeyboard,
                    "text": _(
                        "<b>🔙 Back to Admin Management</b>\n\n"
                        "You are now back in the Admin Management panel. Manage your admins and permissions here."
                    ),
                },
                _(admin_panel_keyboards.BackToBroadcastPanelKeyboard.Texts.BACK_TO_BROADCAST_PANEL): {
                    "class": admin_panel_keyboards.BroadcastMessagePanelKeyboard,
                    "text": _(
                        "<b>📢 Back to Broadcast Panel</b>\n\n"
                        "You are now back in the Broadcast Message panel. Send messages to your users here."
                    ),
                },
                _(admin_panel_keyboards.BackToChannelManagementKeyboard.Texts.BACK_TO_CHANNEL_MANAGEMENT): {
                    "class": admin_panel_keyboards.AdminPanelKeyboard,
                    "text": _(
                        "<b>📺 Back to Channel Management</b>\n\n"
                        "You are now back in the Channel Management panel. Manage your channels and posts here."
                    ),
                },
                _(admin_panel_keyboards.BackToUserManagementKeyboard.Texts.BACK_TO_USER_MANAGEMENT): {
                    "class": admin_panel_keyboards.UserManagementKeyboard,
                    "text": _(
                        "<b>👥 Back to User Management</b>\n\n"
                        "You are now back in the User Management panel. View and manage your users here."
                    ),
                },
                _(admin_panel_keyboards.BackToVpnManagmentKeyboard.Texts.BACK_TO_VPN_MANAGEMENT): {
                    "class": admin_panel_keyboards.VpnManagmentKeyboard,
                    "text": _(
                        "<b>📶 Back to Vpn Management</b>\n\n"
                        "You are now back in the Vpn Management panel. View and manage your vpns here."
                    )  
                },
                _(ButtonsTexts.BACK_TO_ADMIN_PANEL): {
                    "class": admin_panel_keyboards.AdminPanelKeyboard,
                    "text": _(
                        "<b>👑 Back to Admin Panel</b>\n\n"
                        "You are now back in the Admin panel. View and manage your bot here."
                    )
                },
            }
            
            command = event.message.message
            if panel_info := BACKS.get(command):
                
                panel_class: Optional[Type[KeyboardTextBase | KeyboardCallbackBase]] = panel_info.get("class")
                message: Optional[str] = panel_info.get("text", message)
                buttons = panel_class.buttons() if panel_class else buttons
                
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            buttons = None
            logger.error("Error in back handlers.", exc_info=e)
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation  
        

async def user_back_handlers(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
        
            message = _("Hi, Welcome to this panel")
            buttons = user_panel_keyboards.UserPanelKeyboard
            
            # Define a mapping of commands to their corresponding panel classes and texts, use _() for translation
            BACKS: Dict[str, Dict[str, str | Type[KeyboardTextBase | KeyboardCallbackBase] | None]] = {
                Commands.CMD_START: {
                    "class": user_panel_keyboards.UserPanelKeyboard,
                    "text": _(
                        "<b>🔙 Back to Main Menu</b>\n\n"
                        "You are now back in the main menu."
                    ),
                }
            }
            
            command = event.message.message
            if panel_info := BACKS.get(command):
                
                panel_class: Optional[Type[KeyboardTextBase | KeyboardCallbackBase]] = panel_info.get("class")
                message: Optional[str] = panel_info.get("text", message)
                
                buttons = panel_class.buttons() if panel_class else buttons
                
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            logger.error("Error in back handlers.", exc_info=e)
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation  
        

async def back_from_change_operator(event: events.CallbackQuery.Event) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
        
            message = _("Hi, Welcome to this panel")
            buttons = user_panel_keyboards.UserPanelKeyboard.buttons()
            
            parsed = user_panel_keyboards.ChangeOperatorKeyboard.parse_data(event.data)
            if parsed and parsed[0] == user_panel_keyboards.ChangeOperatorKeyboard.Actions.BACK:
                message = _("🔙 You have exited the operator change panel and returned to the main menu.")
                await event.delete()
                return
            
            message = _(Messages.INVALID_COMMAND)
                
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            logger.error("Error in back handlers.", exc_info=e)
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            raise events.StopPropagation  
