import aiosqlite

from discord.ext import commands

from db import get_db
from db.house import House
from db import house
from db.housemates import Housemate
from db import housemates

EXPENSE_CHANNEL = "expenses"

class HouseBotClient(commands.Bot):
    async def on_ready(self):
        print(f"Logged on as {self.user}")
        self.db = await get_db()
        await self._init_house()
        await self._init_housemates()
    
    async def on_member_join(self, member):
        if not member.bot:
            hm = Housemate(member.id, member.name, member.guild.id)
            print(f"Initializing housemate {hm.id}")
            await housemates.create_housemate(self.db, hm)
            print(f"Initialized housemate {hm.id}")
    
    async def on_message(self, message):
        if message.reference:
            print(f"message was a reply")
        else:
            print("MESSAGE NOT REPLY")
            
    async def on_message_edit(self, before_msg, after_msg):
        print("HERHEHRHE")
        if after_msg.reference:
            print(f"edited message was a reply")
        
    async def _init_house(self):
        for guild in self.guilds:
            guild_id = guild.id
            print(f"Initializing {guild_id}")
            expense_channel_id = await self._create_expense_channel(guild)
            h = House(guild_id, expense_channel_id)
            await house.create_house(self.db, h)
            print(f"Initialized {guild_id}")

    async def _create_expense_channel(self, guild):
            """
            Creates a new text channel if it does not exist
            """
            for channel in guild.text_channels:
                if channel.name == EXPENSE_CHANNEL:
                    print(f"found existing {EXPENSE_CHANNEL} in guild {guild.id} with channel id {channel.id}")
                    return channel.id
            
            print(f"No existing {EXPENSE_CHANNEL} found. Creating new channel")
            try:
                new_channel = await guild.create_text_channel(EXPENSE_CHANNEL)
                print(f"created {new_channel} channel with id {new_channel.id} in guild id {guild.id}")
            except Exception as e:
                print(f"An error occurred: {e}")
                return None

            return new_channel.id
                    
    async def _init_housemates(self):
        for guild in self.guilds:
            members = guild.members
            for member in members:
                if not member.bot:
                    hm = Housemate(member.id, member.name, guild.id)
                    print(f"Initializing housemate {hm.id}")
                    await housemates.create_housemate(self.db, hm)
                    print(f"Initialized housemate {hm.id}")
                    
            
            