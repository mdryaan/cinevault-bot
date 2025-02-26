import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder


class MovieDetail(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="movie", description="Get full details for a movie by its TMDB ID")
    @app_commands.describe(movie_id="The TMDB movie ID (use /search to find it)")
    @app_commands.checks.cooldown(1, 5.0, key=lambda i: i.user.id)
    async def movie(self, interaction: discord.Interaction, movie_id: int):
        await interaction.response.send_message(embed=EmbedBuilder.loading("Fetching movie details"))

        detail = await self.bot.tmdb.get_movie_detail(movie_id)

        if not detail:
            await interaction.edit_original_response(
                embed=EmbedBuilder.error(f"No movie found with ID `{movie_id}`. Use `/search` to find a valid ID.")
            )
            return

        embed = EmbedBuilder.movie_detail(detail)
        await interaction.edit_original_response(embed=embed)


async def setup(bot: CineVaultBot):
    await bot.add_cog(MovieDetail(bot))
