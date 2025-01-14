BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p"
POSTER_SIZE = "w500"
BACKDROP_SIZE = "w1280"

SEARCH_MOVIES = f"{BASE_URL}/search/movie"
POPULAR_MOVIES = f"{BASE_URL}/movie/popular"
TRENDING_MOVIES = f"{BASE_URL}/trending/movie/day"
TOP_RATED_MOVIES = f"{BASE_URL}/movie/top_rated"
NOW_PLAYING_MOVIES = f"{BASE_URL}/movie/now_playing"
UPCOMING_MOVIES = f"{BASE_URL}/movie/upcoming"
GENRE_LIST = f"{BASE_URL}/genre/movie/list"
DISCOVER_MOVIES = f"{BASE_URL}/discover/movie"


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
