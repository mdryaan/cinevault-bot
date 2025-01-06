import discord
from discord.ext import commands


class Events(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        await self.bot.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="🎬 movies | /help",
            ),
            status=discord.Status.online,
        )
        print(f"[CineVault] Logged in as {self.bot.user} (ID: {self.bot.user.id})")
        print(f"[CineVault] Connected to {len(self.bot.guilds)} guild(s)")
        print("[CineVault] Bot is ready and watching movies 🍿")

    @commands.Cog.listener()
    async def on_guild_join(self, guild: discord.Guild):
        print(f"[CineVault] Joined guild: {guild.name} (ID: {guild.id})")

    @commands.Cog.listener()
    async def on_disconnect(self):
        print("[CineVault] Disconnected from Discord")

    @commands.Cog.listener()
    async def on_resumed(self):
        print("[CineVault] Connection resumed")


async def setup(bot: commands.Bot):
    await bot.add_cog(Events(bot))
