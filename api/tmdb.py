import asyncio
import aiohttp
from typing import Optional
from . import endpoints
from .models import Movie, MovieDetail


class TMDBClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session: Optional[aiohttp.ClientSession] = None
        self._genre_cache: dict[int, str] = {}

    async def _get_session(self) -> aiohttp.ClientSession:
        if self.session is None or self.session.closed:
            timeout = aiohttp.ClientTimeout(total=10)
            connector = aiohttp.TCPConnector(limit=20, limit_per_host=10)
            self.session = aiohttp.ClientSession(timeout=timeout, connector=connector)
        return self.session

    async def _get(self, url: str, params: dict = None) -> dict:
        session = await self._get_session()
        query = {"api_key": self.api_key, **(params or {})}

        for attempt in range(3):
            try:
                async with session.get(url, params=query) as response:
                    if response.status == 200:
                        return await response.json()
                    if response.status == 404:
                        return {}
                    if response.status == 429:
                        retry_after = float(response.headers.get("Retry-After", 2))
                        await asyncio.sleep(retry_after)
                        continue
                    await asyncio.sleep(1)
            except (aiohttp.ClientError, asyncio.TimeoutError):
                if attempt == 2:
                    raise
                await asyncio.sleep(2 ** attempt)
        return {}

    async def close(self):
        if self.session and not self.session.closed:
            await self.session.close()

    async def _load_genres(self):
        if self._genre_cache:
            return
        data = await self._get(endpoints.GENRE_LIST)
        for genre in data.get("genres", []):
            self._genre_cache[genre["id"]] = genre["name"]

    async def get_genre_id(self, genre_name: str) -> Optional[int]:
        await self._load_genres()
        normalized = genre_name.lower().strip()
        for gid, gname in self._genre_cache.items():
            if gname.lower() == normalized:
                return gid
        return None

    async def get_genre_name(self, genre_id: int) -> str:
        await self._load_genres()
        return self._genre_cache.get(genre_id, "Unknown")

    async def search_movies(self, query: str, page: int = 1) -> tuple[list[Movie], int]:
        if not query or not query.strip():
            return [], 0
        data = await self._get(endpoints.SEARCH_MOVIES, {"query": query.strip(), "page": page})
        results = data.get("results", [])
        if not results:
            return [], 0
        movies = [Movie.from_dict(m) for m in results if m.get("id")]
        total_pages = data.get("total_pages", 1)
        return movies, min(total_pages, 500)

    async def get_popular(self, page: int = 1) -> list[Movie]:
        data = await self._get(endpoints.POPULAR_MOVIES, {"page": page})
        return [Movie.from_dict(m) for m in data.get("results", [])]

    async def get_trending(self) -> list[Movie]:
        data = await self._get(endpoints.TRENDING_MOVIES)
        return [Movie.from_dict(m) for m in data.get("results", [])]

    async def get_top_rated(self, page: int = 1) -> list[Movie]:
        data = await self._get(endpoints.TOP_RATED_MOVIES, {"page": page})
        return [Movie.from_dict(m) for m in data.get("results", [])]

    async def get_now_playing(self) -> list[Movie]:
        data = await self._get(endpoints.NOW_PLAYING_MOVIES)
        return [Movie.from_dict(m) for m in data.get("results", [])]

    async def get_upcoming(self) -> list[Movie]:
        data = await self._get(endpoints.UPCOMING_MOVIES)
        return [Movie.from_dict(m) for m in data.get("results", [])]

    async def get_movie_detail(self, movie_id: int) -> Optional[MovieDetail]:
        detail_data, credits_data = await asyncio.gather(
            self._get(endpoints.movie_detail_url(movie_id)),
            self._get(endpoints.movie_credits_url(movie_id)),
        )
        if not detail_data:
            return None
        return MovieDetail.from_dict(detail_data, credits_data)

    async def get_recommendations_by_genre(self, genre_id: int, page: int = 1) -> list[Movie]:
        data = await self._get(
            endpoints.DISCOVER_MOVIES,
            {"with_genres": genre_id, "sort_by": "popularity.desc", "page": page},
        )
        return [Movie.from_dict(m) for m in data.get("results", [])]
