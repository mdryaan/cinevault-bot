from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional
from .endpoints import poster_url, backdrop_url


@dataclass
class Video:
    key: str
    name: str
    site: str
    video_type: str

    @property
    def youtube_url(self) -> str:
        if self.site == "YouTube":
            return f"https://www.youtube.com/watch?v={self.key}"
        return ""

    @classmethod
    def from_dict(cls, data: dict) -> Video:
        return cls(
            key=data.get("key", ""),
            name=data.get("name", ""),
            site=data.get("site", ""),
            video_type=data.get("type", ""),
        )


@dataclass
class Movie:
    id: int
    title: str
    overview: str
    release_date: str
    vote_average: float
    vote_count: int
    genre_ids: list[int]
    poster_path: Optional[str]
    backdrop_path: Optional[str]
    popularity: float

    @property
    def poster_url(self) -> str:
        return poster_url(self.poster_path or "")

    @property
    def year(self) -> str:
        return self.release_date[:4] if self.release_date else "N/A"

    @classmethod
    def from_dict(cls, data: dict) -> "Movie":
        return cls(
            id=data.get("id", 0),
            title=data.get("title", "Unknown"),
            overview=data.get("overview", ""),
            release_date=data.get("release_date", ""),
            vote_average=data.get("vote_average", 0.0),
            vote_count=data.get("vote_count", 0),
            genre_ids=data.get("genre_ids", []),
            poster_path=data.get("poster_path"),
            backdrop_path=data.get("backdrop_path"),
            popularity=data.get("popularity", 0.0),
        )


@dataclass
class CastMember:
    name: str
    character: str
    profile_path: Optional[str]

    @classmethod
    def from_dict(cls, data: dict) -> "CastMember":
        return cls(
            name=data.get("name", ""),
            character=data.get("character", ""),
            profile_path=data.get("profile_path"),
        )


@dataclass
class MovieDetail:
    id: int
    title: str
    tagline: str
    overview: str
    release_date: str
    vote_average: float
    vote_count: int
    runtime: Optional[int]
    budget: int
    revenue: int
    genres: list[dict]
    poster_path: Optional[str]
    backdrop_path: Optional[str]
    homepage: Optional[str]
    status: str
    cast: list[CastMember] = field(default_factory=list)

    @property
    def poster_url(self) -> str:
        return poster_url(self.poster_path or "")

    @property
    def backdrop_url(self) -> str:
        return backdrop_url(self.backdrop_path or "")

    @property
    def year(self) -> str:
        return self.release_date[:4] if self.release_date else "N/A"

    @property
    def genre_names(self) -> list[str]:
        return [g["name"] for g in self.genres]

    @property
    def formatted_runtime(self) -> str:
        if not self.runtime:
            return "N/A"
        hours = self.runtime // 60
        minutes = self.runtime % 60
        if hours:
            return f"{hours}h {minutes}m"
        return f"{minutes}m"

    @property
    def formatted_budget(self) -> str:
        if not self.budget:
            return "N/A"
        return f"${self.budget:,}"

    @property
    def formatted_revenue(self) -> str:
        if not self.revenue:
            return "N/A"
        return f"${self.revenue:,}"

    @classmethod
    def from_dict(cls, data: dict, credits: dict) -> "MovieDetail":
        cast_data = credits.get("cast", [])[:8]
        cast = [CastMember.from_dict(c) for c in cast_data]
        return cls(
            id=data.get("id", 0),
            title=data.get("title", "Unknown"),
            tagline=data.get("tagline", ""),
            overview=data.get("overview", ""),
            release_date=data.get("release_date", ""),
            vote_average=data.get("vote_average", 0.0),
            vote_count=data.get("vote_count", 0),
            runtime=data.get("runtime"),
            budget=data.get("budget", 0),
            revenue=data.get("revenue", 0),
            genres=data.get("genres", []),
            poster_path=data.get("poster_path"),
            backdrop_path=data.get("backdrop_path"),
            homepage=data.get("homepage"),
            status=data.get("status", ""),
            cast=cast,
        )
