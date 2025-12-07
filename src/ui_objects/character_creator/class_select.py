import discord

class ClassSelect(discord.ui.Select):
    def __init__(self, container):
        self.container = container

        options = [
                discord.SelectOption(label="knight", description="a tough knight of the guard"),
                discord.SelectOption(label="wizard", description="a smart, powerfull spellcaster"),
                discord.SelectOption(label="ranger", description="agile ranged fighter"),
            ]
        
        super().__init__(
                placeholder="pick a class",
                min_values=1,
                max_values=1,
                options=options
            )
        
    async def callback(self, interaction: discord.Interaction):
        chosen = self.values[0]
        await interaction.response.send_message(
            f"You chose **{chosen}**!",
			ephemeral=True  # only visible to the user
		)


