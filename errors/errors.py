from utils.message import bot_message

class HouseBotException(Exception):
    pass


async def bot_error(ctx, msg):
    await bot_message(ctx, msg)
    raise HouseBotException(msg)