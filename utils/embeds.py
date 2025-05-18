import discord
from api.models import Movie, MovieDetail
from .constants import COLORS, DEFAULT_THUMBNAIL
from .formatter import format_rating, format_genre_badges, truncate, format_cast


def _color(key: str) -> discord.Color:
    return COLORS.get(key, discord.Color.blurple())


class EmbedBuilder:
    @staticmethod
    def _base(title: str, color: discord.Color, description: str = "") -> discord.Embed:
        embed = discord.Embed(title=title, description=description, color=color)
        embed.set_footer(text="Powered by TMDB • CineVault Bot")
        return embed

    @staticmethod
    def error(message: str) -> discord.Embed:
        embed = discord.Embed(
            title="❌ Something went wrong",
            description=message,
            color=COLORS["error"],
        )
        embed.set_footer(text="CineVault Bot")
        return embed

    @staticmethod
    def loading(action: str = "Fetching results") -> discord.Embed:
        embed = discord.Embed(
            title=f"⏳ {action}...",
            description="Please wait while we fetch data from TMDB.\n\n`▓▓▓▓▓▓▓░░░ Loading...`",
            color=discord.Color.light_grey(),
        )
        embed.set_footer(text="This usually takes under a second")
        return embed

    @staticmethod
    def movie_card(movie: Movie, index: int, total: int, color_key: str = "search") -> discord.Embed:
        embed = discord.Embed(
            title=f"🎬 {movie.title} ({movie.year})",
            description=truncate(movie.overview, 350) or "No description available.",
            color=COLORS.get(color_key, COLORS["search"]),
        )
        embed.add_field(name="Rating", value=format_rating(movie.vote_average), inline=True)
        embed.add_field(name="Movie ID", value=f"`{movie.id}`", inline=True)
        embed.add_field(name="Popularity", value=f"📈 {movie.popularity:.1f}", inline=True)

        if movie.poster_url:
            embed.set_thumbnail(url=movie.poster_url)
        else:
            embed.set_thumbnail(url=DEFAULT_THUMBNAIL)

        embed.set_footer(text=f"Result {index} of {total} • Powered by TMDB")
        return embed

    @staticmethod
    def movie_list(
        movies: list[Movie],
        title: str,
        color_key: str,
        page: int = 1,
        total_pages: int = 1,
    ) -> discord.Embed:
        embed = discord.Embed(title=title, color=COLORS.get(color_key, COLORS["search"]))

        for i, movie in enumerate(movies, start=1):
            rating = format_rating(movie.vote_average)
            year = f"({movie.year})" if movie.year != "N/A" else ""
            value = f"{rating}\n{truncate(movie.overview, 100) or 'No description.'}"
            embed.add_field(
                name=f"{i}. {movie.title} {year}",
                value=value,
                inline=False,
            )

        first_with_poster = next((m for m in movies if m.poster_url), None)
        if first_with_poster:
            embed.set_thumbnail(url=first_with_poster.poster_url)

        embed.set_footer(text=f"Page {page} of {total_pages} • Powered by TMDB")
        return embed

    @staticmethod
    def movie_detail(movie: MovieDetail) -> discord.Embed:
        embed = discord.Embed(
            title=f"🎬 {movie.title} ({movie.year})",
            description=f"*{movie.tagline}*\n\n{truncate(movie.overview, 400)}" if movie.tagline
            else truncate(movie.overview, 400),
            color=COLORS["movie"],
        )

        embed.add_field(name="⭐ Rating", value=format_rating(movie.vote_average), inline=True)
        embed.add_field(name="🕐 Runtime", value=movie.formatted_runtime, inline=True)
        embed.add_field(name="📅 Release", value=movie.release_date or "N/A", inline=True)

        embed.add_field(name="💰 Budget", value=movie.formatted_budget, inline=True)
        embed.add_field(name="💵 Revenue", value=movie.formatted_revenue, inline=True)
        embed.add_field(name="🎭 Status", value=movie.status or "N/A", inline=True)

        genre_str = format_genre_badges(movie.genre_names)
        embed.add_field(name="🎪 Genres", value=genre_str or "N/A", inline=False)

        cast_str = format_cast(movie.cast)
        embed.add_field(name="🎭 Top Cast", value=cast_str, inline=False)

        if movie.poster_url:
            embed.set_thumbnail(url=movie.poster_url)
        else:
            embed.set_thumbnail(url=DEFAULT_THUMBNAIL)

        if movie.backdrop_url:
            embed.set_image(url=movie.backdrop_url)

        embed.add_field(name="🆔 Movie ID", value=f"`{movie.id}`", inline=True)
        if movie.homepage:
            embed.add_field(name="🌐 Homepage", value=f"[Visit]({movie.homepage})", inline=True)

        embed.set_footer(text=f"Votes: {movie.vote_count:,} • Powered by TMDB")
        return embed

    @staticmethod
    def watchlist_view(movies: list[dict], user_name: str) -> discord.Embed:
        embed = discord.Embed(
            title=f"📌 {user_name}'s Watchlist",
            color=COLORS["watchlist"],
        )

        if not movies:
            embed.description = "Your watchlist is empty. Use `/watchlist add <id>` to add movies!"
            return embed

        for i, entry in enumerate(movies, start=1):
            embed.add_field(
                name=f"{i}. {entry['title']} ({entry.get('year', 'N/A')})",
                value=f"⭐ {entry.get('rating', 'N/A')} • ID: `{entry['id']}`",
                inline=False,
            )

        embed.set_footer(text=f"{len(movies)} movie(s) saved • Powered by TMDB")
        return embed

    @staticmethod
    def watchlist_entry(title: str, movie_id: int, year: str, rating: str) -> discord.Embed:
        embed = discord.Embed(
            title="📌 Watchlist Updated",
            color=COLORS["watchlist"],
        )
        embed.add_field(name="Title", value=title, inline=True)
        embed.add_field(name="Year", value=year, inline=True)
        embed.add_field(name="Rating", value=f"⭐ {rating}", inline=True)
        embed.add_field(name="ID", value=f"`{movie_id}`", inline=True)
        embed.set_footer(text="CineVault Bot")
        return embed

    @staticmethod
    def no_results(query: str = "") -> discord.Embed:
        embed = discord.Embed(
            title="🔍 No Results Found",
            description=f"No movies found{f' for **{query}**' if query else ''}. Try a different search.",
            color=COLORS["error"],
        )
        embed.set_footer(text="Powered by TMDB • CineVault Bot")
        return embed
