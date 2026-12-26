import os
import discord
from dotenv import load_dotenv
from discord.ext import commands
from discord import app_commands

# Load environment variables
load_dotenv()

# Configuration
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")

# Validate configuration
if not TOKEN:
    raise ValueError("Discord token is missing")

if not GUILD_ID:
    raise ValueError("Guild ID is missing")

GUILD_ID = int(GUILD_ID) # discord uses snowflake (int) for server, channel, user, messages

# establish server reference
GUILD = discord.Object(id=GUILD_ID)

# Configure Discord intents
intents = discord.Intents.default() 

# Create bot class
class TowerBot(commands.Bot):
    async def setup_hook(self):
        synced = await self.tree.sync(guild=GUILD)

        print(f"Synced {len(synced)} slash command(s)")

bot = TowerBot(
    command_prefix="!",
    intents=intents
)

# Handle bot startup
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print(f"Connected to {len(bot.guilds)} server(s)")

# basic ping command to check if the bot is up and responsive
@bot.tree.command(
    name="ping",
    description="Check the bot's connection latency",
    guild=GUILD
)
async def ping(interaction: discord.Interaction):

    latency = round(bot.latency * 1000)

    await interaction.response.send_message(
        f"🏓 Pong, {interaction.user.display_name}! \n 📡 Latency:  {latency}ms",
        ephemeral=True
    )

# Start bot
bot.run(TOKEN)