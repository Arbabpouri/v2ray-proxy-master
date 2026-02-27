from typing import Optional
from pydantic import BaseModel
from telethon import types, Button
from app.constants.text_common import ButtonsTexts
from app.core.i18n import _
from app.bot.keyboards.base import KeyboardCallbackBase, KeyboardTextBase
from app.schemas.channel import ChannelModelDomain
from app.infrastructure.db.models.enum import OperatorsEnum


class UserPanelKeyboard(KeyboardTextBase):
    
    class Texts:
        GET_V2RAY = _("🚀 Get V2Ray Config")
        GET_PROXY = _("🌐 Get Telegram Proxy")
        GET_NAPSTERNET = _("⚡ Get Napsternet Config")
        CHANGE_OPERATOR = _("📡 Change Operator")
    
    @classmethod
    def buttons(cls) -> list[list[Button]]:
        return [
            [
                cls.text(cls.Texts.GET_NAPSTERNET),
            ],
            [
                cls.text(cls.Texts.GET_PROXY),
                cls.text(cls.Texts.GET_V2RAY),
            ],
            [
                cls.text(cls.Texts.CHANGE_OPERATOR),
            ],
        ]


class ChangeOperatorKeyboard(KeyboardCallbackBase):
    
    prefix: str = "changeOp"  # change operator
    
    class Actions:
        CHANGE: str = "ch"  # change
        BACK: str = "bc"  # back
    
    class Kwargs(BaseModel):
        opname: str  # Operator name
    
    @classmethod
    def buttons(cls):
        row_size = 2

        all_buttons = [
            cls.inline(
                text=operator.value,
                action=cls.Actions.CHANGE,
                kwargs=cls.Kwargs(opname=operator.name)
            )
            for operator in OperatorsEnum
        ]
        
        buttons = [all_buttons[i:i+row_size] for i in range(0, len(all_buttons), row_size)]
        buttons.append(
            [
                cls.inline(text=_(ButtonsTexts.BACK_TO_USER_PANEL), action=cls.Actions.BACK,)
            ]
        )
        return buttons


class VpnServiceActionsKeyboard(KeyboardCallbackBase):
    
    prefix: str = "vr"
    
    class Actions:
        ACTIVATE : str = "activate"
        DEACTIVATE : str = "deactivate"
        NEXT_SERVICE : str = "next"
    
    class Kwargs(BaseModel):
        vid: Optional[int] = None
        vt: Optional[str] = None
    
    @classmethod
    def buttons(cls, vpn_id: int, vpn_type: str):
        return [
            [
                cls.inline(text=_("✅ Yes, Connected"), action=cls.Actions.ACTIVATE, kwargs=cls.Kwargs(vid=vpn_id)),
                cls.inline(text=_("❌ No, Not Connected"), action=cls.Actions.DEACTIVATE, kwargs=cls.Kwargs(vid=vpn_id)),
            ],
            [
                cls.inline(text=_("Next Service ⏭"), action=cls.Actions.NEXT_SERVICE , kwargs=cls.Kwargs(vt=vpn_type)),
            ]
        ]


class ChannelMembership(KeyboardCallbackBase):
    prefix: str = "cms"
    
    class Actions:
        CHECK = "check"
    
    @classmethod
    def buttons(cls, channels: list[ChannelModelDomain]) -> list[list[types.KeyboardButtonCallback | types.KeyboardButtonUrl]] | None:
        
        if not channels:
            return None
        
        buttons = []
        
        for channel in channels:
            buttons.append(
                [
                    cls.url(text=channel.channel_name, url=channel.channel_url),
                ]
            )
        
        buttons.append(
            [
                cls.inline(text=_("🔃 Check Membership"), action=cls.Actions.CHECK),
            ]
        )
        
        return buttons
