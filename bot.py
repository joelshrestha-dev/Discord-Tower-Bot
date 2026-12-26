import os
import discord
from dotenv import load_dotenv
from discord.ext import commands

# Load environment variables
load_dotenv()

# Configuration
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")
SYNC_COMMANDS = os.getenv("SYNC_COMMANDS", "false").lower() == "true"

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

        # Load extensions
        await self.load_extension("cogs.general")
        await self.load_extension("cogs.submissions")

        print("Loaded general commands")
        print("Loaded submissions commands")
        

        # Copy commands to development server
        self.tree.copy_global_to(guild=GUILD)

        # Synchronise commands with Discord
        if SYNC_COMMANDS:
            print("Synchronising slash commands...")

            synced = await self.tree.sync(guild=GUILD)

            print(f"Synced {len(synced)} slash command(s)")
        else:
            print("Skipping slash command synchronisation")

bot = TowerBot(
    command_prefix=commands.when_mentioned,
    intents=intents
)

# Handle bot startup
@bot.event
async def on_ready():
    print("--------------------------------")
    print(f"Logged in as {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print(f"Connected to {len(bot.guilds)} server(s)")
    print("--------------------------------")

# Start bot
bot.run(TOKEN)