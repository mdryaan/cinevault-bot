import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.constants import COLORS, BOT_VERSION


class Help(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="help", description="View all CineVault commands and what they do")
    @app_commands.checks.cooldown(1, 5.0, key=lambda i: i.user.id)
    async def help(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="🎬 CineVault — Command Reference",
            description="Your personal cinematic Discord companion. Discover, track, and explore movies powered by TMDB.",
            color=COLORS["help"],
        )

        embed.add_field(
            name="🔍 Discovery",
            value=(
                "`/search <title>` — Search movies by title with paginated results\n"
                "`/popular` — Top popular movies right now\n"
                "`/trending` — What's trending today\n"
                "`/toprated` — Greatest movies of all time\n"
                "`/nowplaying` — What's in theatres now\n"
                "`/upcoming` — Coming soon to theatres"
            ),
            inline=False,
        )

        embed.add_field(
            name="🎭 Details & Recommendations",
            value=(
                "`/movie <id>` — Full details: cast, budget, runtime, genres\n"
                "`/recommend <genre>` — Movies by genre (Action, Horror, Romance…)"
            ),
            inline=False,
        )

        embed.add_field(
            name="📌 Watchlist",
            value=(
                "`/watchlist add <id>` — Save a movie to your personal list\n"
                "`/watchlist view` — See everything you've saved\n"
                "`/watchlist remove <id>` — Remove a movie from your list"
            ),
            inline=False,
        )

        embed.add_field(
            name="💡 Tips",
            value=(
                "• Use `/search` first to find a movie ID, then pass it to `/movie` or `/watchlist add`\n"
                "• Paginated results support ⏮ ◀ ▶ ⏭ navigation buttons\n"
                "• All watchlist data is saved per user"
            ),
            inline=False,
        )

        embed.set_footer(text=f"CineVault v{BOT_VERSION} • Powered by TMDB")
        await interaction.response.send_message(embed=embed)


async def setup(bot: CineVaultBot):
    await bot.add_cog(Help(bot))
