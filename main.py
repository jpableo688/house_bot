import os

import discord
from dotenv import load_dotenv

from client import HouseBotClient

from db.expenses import (Expense, create_expense)

from utils import is_valid_dollar_input
from utils.message import (mention, bot_help, bot_reply, create_expense_msg)
from utils.prompts import EPENSE_DETAILS_MSG

from errors import bot_error

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = HouseBotClient(command_prefix="!", intents=intents, root_logger=True)

@bot.command(name="expense", description="Add a new expense")
async def expense(ctx):    
    msg = ctx.message.content.split(" ")
    if len(msg) != 2:
        await bot_error(ctx, 'Expense usage incorrect. Type "!expense help" for correct usage.')
    
    if msg[1].lower() == "help":
        await bot_help(ctx)
        return
        
    if not is_valid_dollar_input(msg[1]):
        await bot_error(ctx, "Expense value is not valid!")

    paid_by_id = ctx.author.id
    amount = float(msg[1].replace("$", ""))
        
    reply_msg = await bot_reply(ctx, f"{mention(paid_by_id)} created new expense for ${format(amount, '.2f')}. \n{EPENSE_DETAILS_MSG}")
    expense_msg = await create_expense_msg(ctx, f"{mention(paid_by_id)} added a new expense for ${amount}")
    
    print(reply_msg.id)
    print(expense_msg.id)
    
    exp = Expense(message_id=reply_msg.id,
                  expense_message_id=expense_msg.id, 
                  total_amount=amount,
                  paid_by=paid_by_id)
    
    await create_expense(bot.db, exp)
    
    
bot.run(TOKEN)
