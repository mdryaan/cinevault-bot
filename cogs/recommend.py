import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder
from utils.pagination import PaginationView


class Recommend(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="recommend", description="Get movie recommendations by genre")
    @app_commands.describe(genre="Genre name (e.g. Action, Comedy, Horror, Romance)")
    @app_commands.checks.cooldown(1, 8.0, key=lambda i: i.user.id)
    async def recommend(self, interaction: discord.Interaction, genre: str):
        await interaction.response.send_message(embed=EmbedBuilder.loading(f"Finding {genre} movies"))

        genre_id = await self.bot.tmdb.get_genre_id(genre)

        if not genre_id:
            await interaction.edit_original_response(
                embed=EmbedBuilder.error(
                    f"Genre **{genre}** not found.\n\nTry: Action, Adventure, Animation, Comedy, Crime, "
                    "Documentary, Drama, Family, Fantasy, Horror, Mystery, Romance, Science Fiction, Thriller, War, Western"
                )
            )
            return

        async def fetch_page(page: int) -> discord.Embed:
            movies = await self.bot.tmdb.get_recommendations_by_genre(genre_id, page=page)
            if not movies:
                return EmbedBuilder.no_results(genre)
            return EmbedBuilder.movie_list(
                movies[:10],
                title=f"🎭 {genre.title()} Movie Recommendations",
                color_key="recommend",
                page=page,
                total_pages=10,
            )

        first_embed = await fetch_page(1)
        view = PaginationView(fetch_page, total_pages=10, current_page=1)
        await interaction.edit_original_response(embed=first_embed, view=view)


async def setup(bot: CineVaultBot):
    await bot.add_cog(Recommend(bot))
