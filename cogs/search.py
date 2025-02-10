import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder
from utils.pagination import PaginationView


class Search(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="search", description="Search for movies by title")
    @app_commands.describe(title="The movie title to search for")
    @app_commands.checks.cooldown(1, 5.0, key=lambda i: i.user.id)
    async def search(self, interaction: discord.Interaction, title: str):
        await interaction.response.send_message(embed=EmbedBuilder.loading("Searching"), ephemeral=False)

        movies, total_pages = await self.bot.tmdb.search_movies(title, page=1)

        if not movies:
            await interaction.edit_original_response(embed=EmbedBuilder.no_results(title))
            return

        async def fetch_page(page: int) -> discord.Embed:
            page_movies, pages = await self.bot.tmdb.search_movies(title, page=page)
            if not page_movies:
                return EmbedBuilder.no_results(title)
            embed = discord.Embed(
                title=f"🔍 Search Results for \"{title}\"",
                color=discord.Color.blurple(),
            )
            for i, movie in enumerate(page_movies, start=1):
                from utils.formatter import format_rating, truncate
                value = f"{format_rating(movie.vote_average)}\n{truncate(movie.overview, 100) or 'No description.'}\nID: `{movie.id}`"
                embed.add_field(
                    name=f"{i}. {movie.title} ({movie.year})",
                    value=value,
                    inline=False,
                )
            if page_movies[0].poster_url:
                embed.set_thumbnail(url=page_movies[0].poster_url)
            embed.set_footer(text=f"Page {page} of {pages} • Powered by TMDB")
            return embed

        first_embed = await fetch_page(1)
        view = PaginationView(fetch_page, total_pages, current_page=1)
        await interaction.edit_original_response(embed=first_embed, view=view)


async def setup(bot: CineVaultBot):
    await bot.add_cog(Search(bot))
