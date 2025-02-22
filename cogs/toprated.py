import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder
from utils.pagination import PaginationView


class TopRated(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="toprated", description="Top rated movies of all time")
    @app_commands.checks.cooldown(1, 10.0, key=lambda i: i.user.id)
    async def toprated(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=EmbedBuilder.loading("Loading top rated movies"))

        async def fetch_page(page: int) -> discord.Embed:
            movies = await self.bot.tmdb.get_top_rated(page=page)
            if not movies:
                return EmbedBuilder.no_results()
            return EmbedBuilder.movie_list(
                movies[:10],
                title="🏆 Top Rated Movies of All Time",
                color_key="top_rated",
                page=page,
                total_pages=10,
            )

        first_embed = await fetch_page(1)
        view = PaginationView(fetch_page, total_pages=10, current_page=1)
        await interaction.edit_original_response(embed=first_embed, view=view)


async def setup(bot: CineVaultBot):
    await bot.add_cog(TopRated(bot))
