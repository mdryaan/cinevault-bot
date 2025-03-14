import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder


class NowPlaying(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="nowplaying", description="Movies currently showing in theatres")
    @app_commands.checks.cooldown(1, 10.0, key=lambda i: i.user.id)
    async def nowplaying(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=EmbedBuilder.loading("Checking theatres"))

        movies = await self.bot.tmdb.get_now_playing()

        if not movies:
            await interaction.edit_original_response(embed=EmbedBuilder.no_results())
            return

        embed = EmbedBuilder.movie_list(
            movies[:10],
            title="🎭 Now Playing in Theatres",
            color_key="now_playing",
            page=1,
            total_pages=1,
        )
        await interaction.edit_original_response(embed=embed)


async def setup(bot: CineVaultBot):
    await bot.add_cog(NowPlaying(bot))
