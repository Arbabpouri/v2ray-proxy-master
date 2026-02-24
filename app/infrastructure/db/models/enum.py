from enum import Enum


class VpnTypeEnum(Enum):
    PROXY = "proxy"
    V2RAY = "v2ray"
    NAPSTERNET = "napsternet"


class OperatorsEnum(Enum):
    HAMRAH_AVVAL = "همراه اول"
    IRANCELL = "ایرانسل"
    SAMANTEL = "سامانتل"
    RIGHTEL = "رایتل"
    SHATEL = "شاتل"
    MOKHABERAT = "مخابرات"
