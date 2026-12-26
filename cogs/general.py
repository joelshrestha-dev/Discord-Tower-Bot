import discord

from discord import app_commands
from discord.ext import commands

class General(commands.Cog):
    
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # basic ping command to check if the bot is up and responsive
    @app_commands.command(
        name="ping",
        description="Check the bot's connection latency"
    )
    async def ping(self, interaction: discord.Interaction):

        latency = round(self.bot.latency * 1000)

        await interaction.response.send_message(
            f"🏓 Pong, {interaction.user.display_name}! \n 📡 Latency:  {latency}ms",
            ephemeral=True # can make a private version of each command maybe
        )

    @app_commands.command(
        name="info",
        description="Display information about the bot and server"
    )
    async def info(self, interaction: discord.Interaction):
        botName = self.bot.user.name
        serverName = interaction.guild.name
        memberCount = interaction.guild.member_count
        userDisplayName = interaction.user.display_name

        await interaction.response.send_message(
            f"Bot Name: {botName}\n Server Name: {serverName}\n Member Count: {memberCount}\n User Display Name: {userDisplayName}"
        )

async def setup(bot: commands.Bot):
    await bot.add_cog(General(bot))