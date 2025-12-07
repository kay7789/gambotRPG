from discord.ext import commands
import discord

from ..ui_objects.character_creator.character_creater_view import CharacterCreatorView

class ProfileCommands(commands.Cog):

    def __init__(self, game):
        self.game = game

    async def cog_before_invoke(self, message) -> None:
        await super().cog_before_invoke(message)
        if not self.game.has_player(message.author.id):
            self.game.add_player(message.author.id, message.author.name)

    @commands.command(
        name = "change_name",
        aliases = ["set name", "name", "change name"],
        brief = "changes your name",
        help = "changes your name (10 characters or less)",
    )
    async def change_name(
        self,
        message,
        new_name= commands.parameter(description="your characters new name"),
    ) -> None:
        if self.game.players[message.author.id].adventurer.set_name(new_name):
            await message.reply(f"name set to {new_name}")
        else:
            await message.reply("invalid name")
    
    @commands.command(
        name="info",
        aliases = ["i"],
        brief = "get info about your character",
        help = "get info about your character",
    )
    async def info(self, message) -> None: #add geting info on other players later
        player = self.game.players[message.author.id]
        text = f"__**{player.name}**__\n" + \
                f"${player.money_string}\n"
        await message.reply(text)

    @commands.command(
        name="create_character",
        aliases=["new character", "create character"]
    )
    async def create_character(self,message) -> None:
        view = CharacterCreatorView()
        await message.send("Pick your class:", view=view)