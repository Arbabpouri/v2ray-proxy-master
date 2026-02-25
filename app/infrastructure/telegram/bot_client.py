import asyncio
from typing import Optional
from telethon import TelegramClient, types
from app.core.settings import settings


class TelegramClientWithInfo(TelegramClient):
    
    bot_info = None
    
    @property
    def info(self) -> types.User | types.InputPeerUser:
        if self.bot_info is None:
            loop = asyncio.get_event_loop()
            self.bot_info = loop.run_until_complete(self.get_me())
        return self.bot_info
        

def get_client(
    session: str, 
    api_id: Optional[int] = settings.api_id, 
    api_hash: Optional[str] = settings.api_hash.get_secret_value(), 
    parse_mode: Optional[str] = "html",
) -> TelegramClientWithInfo:
    
    client = TelegramClientWithInfo(
        session=settings.session_path / session,
        api_id=api_id,
        api_hash=api_hash,
    )
    client.parse_mode = parse_mode
    
    return client


bot = get_client(
    session=settings.bot_session_name
)   
