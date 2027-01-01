import os
import asyncio
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

# Setup Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True  # Required for tracking user joins and member checks

bot = commands.Bot(command_prefix="!", intents=intents)


def describe_command_error(error: Exception) -> str | None:
    """Return a user-facing message for a known command error, or None."""
    error = getattr(error, "original", error)

    if isinstance(error, (commands.MissingPermissions, app_commands.MissingPermissions)):
        return "❌ You do not have the required administrator permissions to run this command."
    if isinstance(error, commands.MissingRequiredArgument):
        return f"❌ Missing required argument: `{error.param.name}`. Check command usage."
    if isinstance(error, (commands.BadArgument, app_commands.CommandSignatureMismatch)):
        return "❌ Invalid input format provided. Please double-check your arguments."
    if isinstance(error, (commands.CommandOnCooldown, app_commands.CommandOnCooldown)):
        return f"⏳ Slow down! Try again in `{error.retry_after:.1f}` seconds."
    if isinstance(error, (commands.CheckFailure, app_commands.CheckFailure)):
        return "❌ You are not authorized to execute this command."
    return None


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} application/slash commands.")
    except Exception as e:
        print(f"Failed to sync slash commands: {e}")


@bot.event
async def on_command_error(ctx: commands.Context, error: Exception):
    """Global error handler for prefix commands and hybrid commands."""
    error = getattr(error, "original", error)

    if isinstance(error, commands.CommandNotFound):
        return

    message = describe_command_error(error)
    if message is None:
        print(f"Ignoring unhandled command error in {ctx.command}: {error}")
        message = "❌ An unexpected error occurred. Please try again later."

    try:
        if ctx.interaction is not None:
            await ctx.send(message, ephemeral=True)
        else:
            await ctx.send(message)
    except discord.HTTPException:
        pass


@bot.tree.error
async def on_app_command_error(
    interaction: discord.Interaction, error: app_commands.AppCommandError
):
    """Global error handler for slash commands."""
    message = describe_command_error(error)
    if message is None:
        print(f"Ignoring unhandled app command error in {interaction.command}: {error}")
        message = "❌ An unexpected error occurred. Please try again later."

    try:
        if interaction.response.is_done():
            await interaction.followup.send(message, ephemeral=True)
        else:
            await interaction.response.send_message(message, ephemeral=True)
    except discord.HTTPException:
        pass


async def load_extensions():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py") and not filename.startswith("_"):
            await bot.load_extension(f"cogs.{filename[:-3]}")
            print(f"Loaded Cog: {filename[:-3]}")


async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
