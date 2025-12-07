import discord, asyncio
from discord.ext import commands
from src.game import Game
from config import config



async def main():
    current_game = Game("saves", config)
    await current_game.setup()
    await current_game.start()

asyncio.run(main())

