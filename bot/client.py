import os
import discord
from discord.ext import commands
from api import TMDBClient


class CineVaultBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(
            command_prefix="!",
            intents=intents,
            help_command=None,
            description="CineVault — Your cinematic Discord companion",
        )
        self.tmdb = TMDBClient(os.getenv("TMDB_API_KEY", ""))

    async def setup_hook(self):
        cog_modules = [
            "cogs.search",
            "cogs.popular",
            "cogs.trending",
            "cogs.toprated",
            "cogs.movie",
            "cogs.watchlist",
            "cogs.recommend",
            "cogs.nowplaying",
            "cogs.upcoming",
            "cogs.help",
        ]
        for module in cog_modules:
            await self.load_extension(module)

        await self.tree.sync()

    async def close(self):
        await self.tmdb.close()
        await super().close()
