import json
import os
import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder

WATCHLIST_PATH = os.path.join("data", "watchlists.json")


def load_watchlists() -> dict:
    if not os.path.exists(WATCHLIST_PATH):
        os.makedirs(os.path.dirname(WATCHLIST_PATH), exist_ok=True)
        return {}
    try:
        with open(WATCHLIST_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}


def save_watchlists(data: dict):
    os.makedirs("data", exist_ok=True)
    with open(WATCHLIST_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


class Watchlist(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    watchlist_group = app_commands.Group(name="watchlist", description="Manage your personal movie watchlist")

    @watchlist_group.command(name="add", description="Add a movie to your watchlist by TMDB ID")
    @app_commands.describe(movie_id="The TMDB movie ID to add")
    @app_commands.checks.cooldown(1, 3.0, key=lambda i: i.user.id)
    async def add(self, interaction: discord.Interaction, movie_id: int):
        await interaction.response.defer()

        detail = await self.bot.tmdb.get_movie_detail(movie_id)
        if not detail:
            await interaction.followup.send(
                embed=EmbedBuilder.error(f"No movie found with ID `{movie_id}`."),
                ephemeral=True,
            )
            return

        watchlists = load_watchlists()
        user_id = str(interaction.user.id)

        if user_id not in watchlists:
            watchlists[user_id] = []

        existing_ids = [m["id"] for m in watchlists[user_id]]
        if movie_id in existing_ids:
            await interaction.followup.send(
                embed=EmbedBuilder.error(f"**{detail.title}** is already in your watchlist."),
                ephemeral=True,
            )
            return

        watchlists[user_id].append({
            "id": movie_id,
            "title": detail.title,
            "year": detail.year,
            "rating": f"{detail.vote_average:.1f}",
        })
        save_watchlists(watchlists)

        embed = discord.Embed(
            title="✅ Added to Watchlist",
            description=f"**{detail.title}** ({detail.year}) has been added to your watchlist.",
            color=discord.Color.green(),
        )
        if detail.poster_url:
            embed.set_thumbnail(url=detail.poster_url)
        embed.set_footer(text="Use /watchlist view to see your list")
        await interaction.followup.send(embed=embed)

    @watchlist_group.command(name="view", description="View your personal watchlist")
    @app_commands.checks.cooldown(1, 5.0, key=lambda i: i.user.id)
    async def view(self, interaction: discord.Interaction):
        await interaction.response.defer()

        watchlists = load_watchlists()
        user_id = str(interaction.user.id)
        movies = watchlists.get(user_id, [])

        embed = EmbedBuilder.watchlist_view(movies, interaction.user.display_name)
        embed.set_footer(text=f"{len(movies)} movie(s) in your list • Use /watchlist remove <id> to remove")
        await interaction.followup.send(embed=embed)

    @watchlist_group.command(name="remove", description="Remove a movie from your watchlist by TMDB ID")
    @app_commands.describe(movie_id="The TMDB movie ID to remove")
    @app_commands.checks.cooldown(1, 3.0, key=lambda i: i.user.id)
    async def remove(self, interaction: discord.Interaction, movie_id: int):
        await interaction.response.defer()

        watchlists = load_watchlists()
        user_id = str(interaction.user.id)
        user_list = watchlists.get(user_id, [])

        original_length = len(user_list)
        updated = [m for m in user_list if m["id"] != movie_id]

        if len(updated) == original_length:
            await interaction.followup.send(
                embed=EmbedBuilder.error(f"Movie with ID `{movie_id}` was not found in your watchlist."),
                ephemeral=True,
            )
            return

        removed = next((m for m in user_list if m["id"] == movie_id), None)
        watchlists[user_id] = updated
        save_watchlists(watchlists)

        embed = discord.Embed(
            title="🗑️ Removed from Watchlist",
            description=f"**{removed['title']}** has been removed from your watchlist.",
            color=discord.Color.orange(),
        )
        embed.set_footer(text="Use /watchlist view to see your updated list")
        await interaction.followup.send(embed=embed)


async def setup(bot: CineVaultBot):
    await bot.add_cog(Watchlist(bot))
