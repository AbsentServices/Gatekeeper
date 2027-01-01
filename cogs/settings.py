import discord
from discord.ext import commands
import database


class Settings(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command(name="setlog", description="Set the channel for security logs.")
    @commands.guild_only()
    @commands.has_permissions(administrator=True)
    async def setlog(self, ctx: commands.Context, channel: discord.TextChannel):
        """Sets the log channel for this server."""
        if not database.set_log_channel(ctx.guild.id, channel.id):
            await ctx.send("❌ Failed to save the log channel. Please try again.")
            return

        can_send = channel.permissions_for(ctx.guild.me).send_messages
        if can_send:
            title = "✅ Log Channel Updated"
            description = f"Security logs and kick reports will now be sent to {channel.mention}."
            color = discord.Color.green()
        else:
            title = "⚠️ Log Channel Updated With a Warning"
            description = (
                f"Security logs and kick reports will be sent to {channel.mention}, "
                "but I cannot send messages in that channel. "
                "Give me the Send Messages permission there, or the logs will not show."
            )
            color = discord.Color.orange()

        embed = discord.Embed(
            title=title,
            description=description,
            color=color,
            timestamp=discord.utils.utcnow(),
        )
        embed.set_footer(text=f"Set by {ctx.author}", icon_url=ctx.author.display_avatar.url)
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Settings(bot))
