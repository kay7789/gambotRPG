import discord

from class_select import ClassSelect

class CharacterCreatorView(discord.ui.View):
	def __init__(self, timeout: float | None = 60):
		super().__init__(timeout=timeout)
		self.add_item(ClassSelect(self))