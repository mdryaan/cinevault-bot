BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p"
POSTER_SIZE = "w500"
BACKDROP_SIZE = "w1280"
PROFILE_SIZE = "w185"


def _url(*parts: str) -> str:
    return "/".join(p.strip("/") for p in [BASE_URL, *parts])


SEARCH_MOVIES = _url("search", "movie")
POPULAR_MOVIES = _url("movie", "popular")
TRENDING_MOVIES = _url("trending", "movie", "day")
TOP_RATED_MOVIES = _url("movie", "top_rated")
NOW_PLAYING_MOVIES = _url("movie", "now_playing")
UPCOMING_MOVIES = _url("movie", "upcoming")
GENRE_LIST = _url("genre", "movie", "list")
DISCOVER_MOVIES = _url("discover", "movie")


def movie_detail_url(movie_id: int) -> str:
    return f"{BASE_URL}/movie/{movie_id}"


def movie_credits_url(movie_id: int) -> str:
    return f"{BASE_URL}/movie/{movie_id}/credits"


def poster_url(path: str) -> str:
    if not path:
        return ""
    return f"{IMAGE_BASE_URL}/{POSTER_SIZE}{path}"


def backdrop_url(path: str) -> str:
    if not path:
        return ""
    return f"{IMAGE_BASE_URL}/{BACKDROP_SIZE}{path}"


def movie_videos_url(movie_id: int) -> str:
    return f"{BASE_URL}/movie/{movie_id}/videos"
