from .constants import STAR_FILLED, GENRE_COLORS
from api.models import Movie


def format_rating(score: float) -> str:
    filled = round(score / 2)
    stars = STAR_FILLED * filled + "☆" * (5 - filled)
    return f"{stars} **{score:.1f}**/10"


def format_genre_badges(genre_names: list[str]) -> str:
    badges = []
    for name in genre_names:
        emoji = GENRE_COLORS.get(name, "🎬")
        badges.append(f"{emoji} {name}")
    return "  ".join(badges) if badges else "N/A"


def format_movie_list(movies: list[Movie], start_index: int = 0) -> str:
    lines = []
    for i, movie in enumerate(movies, start=start_index + 1):
        rating = f"⭐ {movie.vote_average:.1f}"
        year = f"({movie.year})" if movie.year != "N/A" else ""
        lines.append(f"**{i}.** {movie.title} {year} — {rating}")
    return "\n".join(lines)


def truncate(text: str, max_length: int = 300) -> str:
    if len(text) <= max_length:
        return text
    return text[: max_length - 3].rstrip() + "..."


def format_cast(cast_members) -> str:
    if not cast_members:
        return "N/A"
    names = [f"**{m.name}** as {m.character}" for m in cast_members[:6]]
    return "\n".join(names)


def format_overview(text: str, max_length: int = 250) -> str:
    if not text:
        return "No overview available."
    return truncate(text, max_length)


def format_vote_count(count: int) -> str:
    if count >= 1000:
        return f"{count / 1000:.1f}k votes"
    return f"{count} votes"
