import json
import discord
import time

from discord import app_commands
from discord.ext import commands

MAX_JSON_SIZE = 2 * 1024 * 1024
MAX_SCREENSHOT_SIZE = 10 * 1024 * 1024

class Submissions(commands.Cog):

    def __init__(self, bot: commands.Bot):
        self.bot = bot


    @app_commands.command(
    name="submit",
    description="Submit a game export or screenshot"
    )
    @app_commands.describe(
        file="Upload your game JSON file or screenshot",
    )
    @app_commands.checks.cooldown(
        1, 10.0, key=lambda i: i.user.id
    )
    
    async def submit(
        self,
        interaction: discord.Interaction,
        file: discord.Attachment,
    ):
        await interaction.response.defer(thinking=True, ephemeral=True)
        allowed_extensions = (".json", ".png", ".jpg", ".jpeg", ".webp")

        if not file.filename.lower().endswith(allowed_extensions):
            await interaction.response.send_message(
                "❌ Please upload a JSON file, PNG, JPG or WEBP screenshot.",
                ephemeral=True
            )
            return

        


        if file.filename.lower().endswith(".json"):
            json_file = file
            screenshot = None
        else:
            json_file = None
            screenshot = file

        if json_file and json_file.size > MAX_JSON_SIZE:
            await interaction.response.send_message(
                "❌ JSON file exceeds the 2 MiB limit.",
                ephemeral=True
            )
            return

        elif screenshot and screenshot.size > MAX_SCREENSHOT_SIZE:
            await interaction.response.send_message(
                "❌ Screenshot exceeds the 10 MiB limit.",
                ephemeral=True
            )
            return

        # await interaction.response.defer(thinking=True, ephemeral=True)

        try:
            json_bytes = await json_file.read() if json_file else None
            screenshot_bytes = await screenshot.read() if screenshot else None

        except discord.HTTPException:
            await interaction.edit_original_response(
                content="❌ Unable to download the submitted files."
            )
            return

        print(f"Submission received from {interaction.user}")
        game_data = json.loads(json_bytes) if json_bytes else None
        if(game_data is not None):
            print(f"JSON type: {type(game_data).__name__}")

            if isinstance(game_data, dict):

                print(f"Total JSON fields: {len(game_data)}")
                print("-" * 60)

                # for key, value in game_data.items():
                #     print(f"{key}: {type(value).__name__}")

                print("-" * 60)

        if(screenshot_bytes is not None):
            print(f"Screenshot size: {len(screenshot_bytes)} bytes")

        embed = discord.Embed(
            title="📥 Game Submission Received",
            description="Your files have been received and the JSON was parsed.",
            colour=discord.Colour.green(),
            timestamp=discord.utils.utcnow()
        )

        embed.add_field(
            name="Submitted by",
            value=interaction.user.mention,
            inline=False
        )
    
        embed.add_field(
            name="JSON File",
            value=json_file.filename if json_file is not None else "Not provided",
            inline=True
        )

        embed.add_field(
            name="Screenshot",
            value=screenshot.filename if screenshot is not None else "Not provided",
            inline=True
        )

        embed.set_footer(
            text="Tower Bot • Submission System"
        )

        await interaction.edit_original_response(
            embed=embed
        )
    @submit.error
    async def submit_error(
        self,
        interaction: discord.Interaction,
        error: app_commands.AppCommandError
    ):

        if isinstance(error, app_commands.CommandOnCooldown):

            retry_time = int(time.time() + error.retry_after + 1)

            await interaction.response.send_message(
                f"⏳ **Submission on cooldown**\n"
                f"You can submit another file <t:{retry_time}:R>.",
                ephemeral=True
            )
            return

        raise error

async def setup(bot: commands.Bot):
    await bot.add_cog(Submissions(bot))