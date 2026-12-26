import os
import discord
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")

print(f"Discord library version: {discord.__version__}")
print(f"Token loaded: {bool(TOKEN)}")
print(f"Guild ID loaded: {bool(GUILD_ID)}")