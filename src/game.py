import discord
from discord.ext import (commands, tasks)
import json
import os
from datetime import datetime

from .game_commands.basic_commands import BasicCommands
from .game_commands.profile_commands import ProfileCommands
from .player import Player

class Game:
    def __init__(self, save_folder, config):
        self.save_folder = save_folder

        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True

        self.bot = commands.Bot(command_prefix='$', intents=intents)
        self.players = {}
        self.config = config

        self.save_timer = 10

        @self.bot.event
        async def on_ready():
            print(f"Logged in as {self.bot.user} (id={self.bot.user.id})") # type: ignore[reportOptionalMemberAccess]

    async def setup(self):
        await self.bot.add_cog(BasicCommands(self))
        await self.bot.add_cog(ProfileCommands(self))
        self.load()
        self.tick.start()

    async def start(self):
        await self.bot.start(self.config["token"])


    def add_player(self, id, name="no name") -> Player:
        if id in self.players:
            raise ValueError("player with that id already exists")
        self.players[id] = Player(self, id, name)
        return self.players[id]
    
    def replace_player(self, id, name="no name") -> Player:
        self.players[id] = Player(self, id, name)
        return self.players[id]

    def has_player(self, id) -> bool:
        return id in self.players
    
    async def save(self):
        for player in self.players.values():
            with open(f"{self.save_folder}/player_saves/{player.name}", "w") as file:
                json.dump(player.to_dict(), file, indent=4)
        print(f"game saved at {datetime.now()}")

    def load(self):
        print("loading players")
        for file_name in os.listdir(f"{self.save_folder}/player_saves"):
            with open(f"{self.save_folder}/player_saves/{file_name}", "r") as file:
                data = json.load(file)
                player = self.replace_player(data["id"], data["name"])
                player.from_dict(data)
        print("saves successfully loaded")

    @tasks.loop(seconds = 1)
    async def tick(self):
        if self.save_timer <= 0:
            await self.save()
            self.save_timer = self.config["save_interval_seconds"]
        else:
            self.save_timer -= 1