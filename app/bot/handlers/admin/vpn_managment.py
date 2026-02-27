from telethon import events, types
from telethon.custom import Message
from app.infrastructure.telegram.bot_client import bot
from app.core.i18n import async_translate, _
from app.core.settings import settings
from app.bot.keyboards.admin_panel import (
    VpnManagmentKeyboard,
    BackToVpnManagmentKeyboard,
    DeleteVpnKeyboard,
    GetOperatorForAddVpnKeyboard,
    GetVpnTypeForAddVpnKeyboard,
)
from app.infrastructure.logging.logger import get_logger
from app.infrastructure.db.models.enum import OperatorsEnum, VpnTypeEnum
from app.services.user_service import user_service
from app.services.vpn_service import vpn_service
from app.core.states import States
from app.constants.text_common import Messages


logger = get_logger(__file__)


async def vpn_management(event: Message) -> None:
    
    async with async_translate(user_id=event.sender_id):
        try:
            
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
                
            text: str = str(event.message.message)
            message = "Default Text"
            buttons =  VpnManagmentKeyboard.buttons()
                            
            if text == _(VpnManagmentKeyboard.Texts.VIEW):
                message = _(
                    "👁 <b>View Vpn</b>\n"
                    "Please enter Vpn ID 💡"
                )
                buttons = BackToVpnManagmentKeyboard.buttons()
                await user_service.set_user_cache(
                    telegram_user_id=event.sender_id, 
                    state=States.GET_VPN_ID_FOR_VIEW.value
                )
                return

            elif text == _(VpnManagmentKeyboard.Texts.ADD):
                message = _(
                    "➕ <b>Add a New Vpn</b>\n"
                    "Please select operator 📱"
                )
                buttons = GetOperatorForAddVpnKeyboard.buttons()
                
                await user_service.set_user_cache(
                    telegram_user_id=event.sender_id, 
                    state=States.GET_VPN_OPERATOR_FOR_ADD.value
                )
                return

            elif text == _(VpnManagmentKeyboard.Texts.REMOVE):
                message = _(
                    "❌ <b>Remove Vpn</b>\n"
                    "Please enter Vpn ID 💡"
                )
                
                buttons = BackToVpnManagmentKeyboard.buttons()
                
                await user_service.set_user_cache(
                    telegram_user_id=event.sender_id, 
                    state=States.GET_VPN_ID_FOR_DELETE.value
                )
                return
            
            else:
                message = _(Messages.INVALID_COMMAND)
                return

        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            logger.error("Error in vpn management.", exc_info=e)
            message = _(Messages.ERROR_IN_PROCESSING)
        finally:
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons
            )
            raise events.StopPropagation


async def del_view_admin(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            vpn_id: str = str(event.message.message)
            buttons = BackToVpnManagmentKeyboard.buttons()
            delete_button = None
            
            user_cache = await user_service.get_user_cache(
                telegram_user_id=event.sender_id
            )
            
            if not user_cache:
                message = _(Messages.INVALID_COMMAND)
                buttons = VpnManagmentKeyboard.buttons()
                return
            
            if not vpn_id.isdigit():
                message = _(Messages.INVALID_VPN_ID) % {"vpn_id": vpn_id}
                return
            
            vpn_id = int(vpn_id)
            
            vpn_exist = await vpn_service.get_vpn(id=vpn_id)
            
            if not vpn_exist:
                message = _(Messages.INVALID_VPN_ID)
                return
            
            await user_service.delete_user(
                telegram_user_id=event.sender_id
            )
            
            get_vpn = await bot.get_messages(
                vpn_exist.chat_id,
                ids=vpn_exist.message_id
            )
            
            if not get_vpn:
                message = _(Messages.INVALID_VPN_ID)
                await vpn_service.delete_vpn(
                    chat_id=vpn_exist.chat_id,
                    message_id=vpn_exist.message_id
                )
                return
            
            message = get_vpn
            buttons = VpnManagmentKeyboard.buttons()
            
            delete_button = DeleteVpnKeyboard.buttons(vpn_id=vpn_id)

        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            logger.error("Error in del or view vpn.", exc_info=e)
            buttons = VpnManagmentKeyboard.buttons()
            message = _(Messages.ERROR_IN_PROCESSING)
        finally:
            
            send_messgae = await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            
            if delete_button:
                await bot.send_message(
                    entity=event.chat_id,
                    message=_(Messages.ARE_YOU_SURE),
                    buttons=delete_button,
                    reply_to=send_messgae.id
                )
                
            
            raise events.StopPropagation


async def delete_vpn(event: events.CallbackQuery.Event) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            message = "Default Text"
            buttons = VpnManagmentKeyboard.buttons()
            await user_service.delete_user_cache(
                telegram_user_id=event.sender_id
            )
            await event.delete()
            
            parsed = DeleteVpnKeyboard.parse_data(event.data)
            if not parsed:
                message = _(Messages.INVALID_COMMAND)
                return
            
            action, payloads = parsed
            payloads: DeleteVpnKeyboard.Kwargs
            
            if not payloads or not isinstance(payloads.vid, int):
                message = _(Messages.INVALID_COMMAND)
                return
            
            vpn_exist = await vpn_service.get_vpn(id=payloads.vid)
            if not vpn_exist:
                message = _(Messages.INVALID_VPN_ID) % {"vpn_id": payloads.vid}
                return
            elif action == DeleteVpnKeyboard.Actions.YES:
                await vpn_service.delete_vpn(
                    chat_id=vpn_exist.chat_id,
                    message_id=vpn_exist.message_id,
                )
                message = _("✅ Vpn with ID <code>%(vpn_id)d</code> deleted.") % {"vpn_id": payloads.vid}
            elif action == DeleteVpnKeyboard.Actions.NO:
                message = _("💤 Delete vpn canceled.")
                return
            else:
                message = _(Messages.INVALID_COMMAND)
                return
            
        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            logger.error("Error in get operator for add vpn.", exc_info=e)
            message = _(Messages.ERROR_IN_PROCESSING)
        finally:
            
            await bot.send_message(
                entity=event.chat_id,
                message=message,
                buttons=buttons,
            )
            
            raise events.StopPropagation


async def get_operator_for_add_vpn(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            message = None
            
            text: str = event.message.message
            buttons = GetOperatorForAddVpnKeyboard.buttons()
            
            try:
                operator = OperatorsEnum(value=text)
            except ValueError:
                message = _("⚠ Please select operator from keyboard.")
                return

            await user_service.set_user_cache(
                telegram_user_id=event.sender_id,
                state=States.GET_VPN_TYPE_FOR_ADD.value,
                vpn_operator_name=operator.name
            )
            
            message = _("🆗 Please select vpn type.")
            buttons = GetVpnTypeForAddVpnKeyboard.buttons()

        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            logger.error("Error in get operator for add vpn.", exc_info=e)
            buttons = VpnManagmentKeyboard.buttons()
            message = _(Messages.ERROR_IN_PROCESSING)
        finally:
            
            if message:
            
                await bot.send_message(
                    entity=event.chat_id,
                    message=message,
                    buttons=buttons,
                )
            
            raise events.StopPropagation


async def get_vpn_type_for_add_vpn(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            message = None
            
            text: str = event.message.message
            buttons = GetVpnTypeForAddVpnKeyboard.buttons()
            
            try:
                vpn_type = VpnTypeEnum(value=text)
            except ValueError:
                message = _("⚠ Please select vpn type from keyboard.")
                return
            
            user_cache = await user_service.get_user_cache(
                telegram_user_id=event.sender_id
            )

            await user_service.set_user_cache(
                telegram_user_id=event.sender_id,
                state=States.GET_VPN_FOR_ADD.value,
                operator_name=user_cache.operator_name,
                vpn_operator_name=vpn_type.name
            )
            
            message = _("🆗 Please select vpn type.")
            buttons = BackToVpnManagmentKeyboard.buttons()

        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            logger.error("Error in get operator for add vpn.", exc_info=e)
            buttons = VpnManagmentKeyboard.buttons()
            message = _(Messages.ERROR_IN_PROCESSING)
        finally:
            
            if message:
            
                await bot.send_message(
                    entity=event.chat_id,
                    message=message,
                    buttons=buttons,
                )
            
            raise events.StopPropagation


async def get_vpn_type_for_add_vpn(event: Message) -> None:
    async with async_translate(user_id=event.sender_id):
        try:
            
            message = None            
            buttons = BackToVpnManagmentKeyboard.buttons()
            
            vpn_geted = event.message
            
            vpn_saved_in_channel = await bot.send_message(
                entity=types.PeerChannel(settings.vpn_channel),
                message=vpn_geted
            )
            
            if not vpn_saved_in_channel:
                message = _(
                    "📛 Please add the bot as an administrator to the VPN channel (ID: %(vpn_channel)d) and try again."
                ) % {"vpn_channel": settings.vpn_channel}
                return
                
            
            user_cache = await user_service.get_user_cache(
                telegram_user_id=event.sender_id
            )
            
            add_vpn = await vpn_service.add_vpn(
                vpn_type=VpnTypeEnum._member_map_.get(user_cache.vpn_type_name),
                operator=OperatorsEnum._member_map_.get(user_cache.operator_name),
                chat_id=settings.vpn_channel,
                message_id=vpn_saved_in_channel.id,
            )
            
            if not add_vpn:
                await user_service.delete_user_cache(
                    telegram_user_id=event.sender_id
                )
                message = _(Messages.ERROR_IN_PROCESSING)
                buttons = VpnManagmentKeyboard.buttons()
                return
            
            message = _(
                "✅ <b>Vpn Added:</b>\n\n"
                "🆔 <b>Vpn ID:</b> <code>%(vpn_id)d</code>\n"
                "📶 <b>Operator:</b> %(operator)s\n"
                "♻ <b>Vpn Type:</b> %(vpn_type)s"
            ) % {
                "vpn_id": add_vpn.id,
                "operator": add_vpn.operator.value,
                "vpn_type": add_vpn.vpn_type.value,
            }
            buttons = VpnManagmentKeyboard.buttons()
            
            await bot.send_message(
                entity=types.PeerChannel(settings.vpn_channel),
                message=message,
                reply_to=vpn_saved_in_channel.id
            )
            
            await user_service.delete_user_cache(
                telegram_user_id=event.sender_id
            )

        except Exception as e:
            await user_service.delete_user_cache(telegram_user_id=event.sender_id)
            logger.error("Error in get operator for add vpn.", exc_info=e)
            buttons = VpnManagmentKeyboard.buttons()
            message = _(Messages.ERROR_IN_PROCESSING)
        finally:
            
            if message:
            
                await bot.send_message(
                    entity=event.chat_id,
                    message=message,
                    buttons=buttons,
                )
            
            raise events.StopPropagation
