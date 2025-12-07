from discord.ext import commands
import discord

class BasicCommands(commands.Cog):

    def __init__(self, game):
        self.game = game

    async def cog_before_invoke(self, message) -> None:
        await super().cog_before_invoke(message)
        if not self.game.has_player(message.author.id):
            self.game.add_player(message.author.id, message.author.name)

    @commands.command(
        name = "hello",
        aliases = ["hi", "hey"],
        brief = "says hello",
        help = "says hello",
    )
    async def hello(self, message) -> None:
        await message.reply("hello")

    @commands.command(
        name = "leaderboard",
        aliases = ["lb", "board"],
        brief = "shows the leaderboard",
        help = "shows all players on the leaderboard, in order of their money",
    )
    async def leaderboard(self, message) -> None:
        sorted_player_list = sorted(self.game.players.values(), key=lambda player: player.money)
        text = "**LEADERBOARD**\n"
        count = 0
        for player in sorted_player_list:
            count += 1
            text += f"**{count}**  {player.name}  ${player.money}\n"
        await message.reply(text)

    @commands.command()
    async def work(self, message) -> None: # to be removed
        player = self.game.players[message.author.id]
        player._money += 1
        await message.reply("you worked")

    @commands.command()
    async def save(self, message) -> None: # to be removed
        self.game.save()
        await message.reply("game saved")
    
    @commands.command()
    async def load(self, message) -> None: # to be removed
        self.game.load()
        await message.reply("game loaded")
        

    