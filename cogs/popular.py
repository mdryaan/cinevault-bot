import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder
from utils.pagination import PaginationView


class Popular(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="popular", description="Browse the most popular movies right now")
    @app_commands.checks.cooldown(1, 10.0, key=lambda i: i.user.id)
    async def popular(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=EmbedBuilder.loading("Loading popular movies"))

        async def fetch_page(page: int) -> discord.Embed:
            movies = await self.bot.tmdb.get_popular(page=page)
            if not movies:
                return EmbedBuilder.no_results()
            return EmbedBuilder.movie_list(
                movies[:10],
                title="🔥 Most Popular Movies Right Now",
                color_key="popular",
                page=page,
                total_pages=10,
            )

        first_embed = await fetch_page(1)
        view = PaginationView(fetch_page, total_pages=10, current_page=1)
        await interaction.edit_original_response(embed=first_embed, view=view)


async def setup(bot: CineVaultBot):
    await bot.add_cog(Popular(bot))
