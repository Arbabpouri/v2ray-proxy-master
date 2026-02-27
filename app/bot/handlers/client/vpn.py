from typing import Dict
from telethon import events, types
from telethon.custom import Message
from app.constants.text_common import Messages
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.services.user_service import user_service
from app.services.vpn_service import vpn_service
from app.services.vpn_rating_service import vpn_rating_service
from app.bot.keyboards import user_panel as user_panel_keyboards
from app.infrastructure.logging.logger import get_logger
from app.infrastructure.db.models.enum import VpnTypeEnum


logger = get_logger(__file__)


async def get_vpn(event: Message | events.CallbackQuery.Event) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            message = "Default Text"
            buttons = user_panel_keyboards.UserPanelKeyboard.buttons()
            vpn = None
            vpn_type = None
            
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            
            if isinstance(event, events.NewMessage.Event):
                
                text: str = str(event.message.message)
                
                VPN_TYPES: Dict[str, VpnTypeEnum] = {
                    _(user_panel_keyboards.UserPanelKeyboard.Texts.GET_PROXY): VpnTypeEnum.PROXY,
                    _(user_panel_keyboards.UserPanelKeyboard.Texts.GET_V2RAY): VpnTypeEnum.V2RAY,
                    _(user_panel_keyboards.UserPanelKeyboard.Texts.GET_NAPSTERNET): VpnTypeEnum.NAPSTERNET,
                }
                
                vpn_type = VPN_TYPES.get(text)
            
            elif isinstance(event, events.CallbackQuery.Event):
                
                parsed = user_panel_keyboards.VpnServiceActionsKeyboard.parse_data(event.data)
                if not parsed:
                    message = _(Messages.INVALID_COMMAND)
                    await event.delete()
                    return
                
                action, payloads = parsed
                payloads: user_panel_keyboards.VpnServiceActionsKeyboard.Kwargs
                
                if (
                    action != user_panel_keyboards.VpnServiceActionsKeyboard.Actions.NEXT_SERVICE or
                    not payloads or
                    not VpnTypeEnum._member_map_.get(payloads.vt)
                ):
                    message = _(Messages.INVALID_COMMAND)
                    await event.delete()
                    return
                
                vpn_type = VpnTypeEnum.__members__.get(payloads.vt)
                
            else:
                message = _(Messages.INVALID_COMMAND)
                return
            
            if not vpn_type:
                message = _(Messages.ERROR_IN_PROCESSING)
                return
            
            user_exist = await user_service.get_user(
                telegram_user_id=event.sender_id
            )

            if not user_exist:
                message = _(Messages.ERROR_IN_PROCESSING)
                return
            
            elif not user_exist.operator:
                message = _(Messages.CHANGE_OPERATOR)
                buttons = user_panel_keyboards.ChangeOperatorKeyboard.buttons()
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
            
            vpn_rating_total = await vpn_rating_service.get_records_count(vpn_id=vpn_info.id)
            
            if vpn_rating_total > 10:
                vpn_rating_is_connected: int = await vpn_rating_service.get_records_count(
                    vpn_id=vpn_info.id,
                    is_connected=True
                )
                rating = int(vpn_rating_is_connected / vpn_rating_total * 100)
                rating_message = _("📶 Connection Rating: %(rating)d") % {"rating": rating}
            else:
                rating_message = _(
                    "🧪 The service is currently under testing.\n"
                    "A total of %(total)d votes have been recorded so far."
                    ) % {"total": vpn_rating_total}
            
            vpn.message = "\n\n".join([vpn.message, rating_message, f"🆔 @{bot.info.username}"])
            message = vpn
            buttons = user_panel_keyboards.VpnServiceActionsKeyboard.buttons(vpn_id=vpn_info.id, vpn_type=vpn_type.name)
            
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


async def vpn_react(event: events.CallbackQuery.Event) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            message = "Default Text"
            
            await user_service.delete_user_cache(
                telegram_user_id=event.sender_id
            )
            
            parsed = user_panel_keyboards.VpnServiceActionsKeyboard.parse_data(event.data)
            
            if not parsed:
                message = _(Messages.INVALID_COMMAND)
                await event.delete()
                return
            
            action, payloads = parsed
            payloads: user_panel_keyboards.VpnServiceActionsKeyboard.Kwargs
            
            if (
                action in [user_panel_keyboards.VpnServiceActionsKeyboard.Actions.ACTIVATE, user_panel_keyboards.VpnServiceActionsKeyboard.Actions.DEACTIVATE] and
                payloads and
                isinstance(payloads.vid, int)
            ):
                
                vote_exist = await vpn_rating_service.get_by_vpn_user_ids(
                    vpn_id=payloads.vid,
                    user_id=event.sender_id
                )
                
                if vote_exist:
                    deleted = await vpn_rating_service.delete_vpn_rating(
                        vpn_id=payloads.vid,
                        user_id=event.sender_id
                    )
                    
                    if not deleted:
                        message = _(Messages.ERROR_IN_PROCESSING)
                        return
                
                added = await vpn_rating_service.add_vpn_rating(
                    vpn_id=payloads.vid,
                    user_id=event.sender_id,
                    is_connected=action == user_panel_keyboards.VpnServiceActionsKeyboard.Actions.ACTIVATE,
                )
                
                if not added:
                    message = _(Messages.ERROR_IN_PROCESSING)
                    return
            
                message = _(
                    "💙 Thanks for your feedback!\n"
                    "Your vote has been recorded successfully."
                )
            
            else:
                message = _(Messages.INVALID_COMMAND)
                return
        
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            message = _(Messages.ERROR_IN_PROCESSING)
            logger.error("Error in vpn react handler.", exc_info=e)
        finally:    
            await event.answer(message=message, alert=True)
            raise events.StopPropagation 
            
