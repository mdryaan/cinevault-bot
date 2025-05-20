# 🎬 CineVault Bot — Your Cinematic Discord Companion

> A full-featured Discord bot that brings the world of cinema directly to your server. Search millions of movies, track what's trending, browse by genre, and build your personal watchlist — all without leaving Discord. Powered by the TMDB API.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![discord.py](https://img.shields.io/badge/discord.py-2.3.2-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discordpy.readthedocs.io/)
[![TMDB](https://img.shields.io/badge/TMDB-API-01B4E4?style=for-the-badge&logo=themoviedatabase&logoColor=white)](https://www.themoviedb.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

---

## Screenshots

![CineVault Search](./public/screenshots/search.png)

| Trending | Movie Detail |
|----------|-------------|
| ![Trending](./public/screenshots/trending.png) | ![Movie](./public/screenshots/movie.png) |

| Watchlist | |
|-----------|--|
| ![Watchlist](./public/screenshots/watchlist.png) | |

---

## Features

- 🔍 **Real-time Search** — Search across millions of movies with paginated results
- 🔥 **Popular & Trending** — Daily trending and most popular movies from TMDB
- 🏆 **Top Rated** — Browse the greatest films ever made
- 🎬 **Full Movie Detail** — Cast, budget, revenue, runtime, genres, and backdrop
- 📌 **Personal Watchlist** — Add, view, and remove movies per user, persisted in JSON
- 🎭 **Genre Recommendations** — Discover movies by genre with pagination
- 🎭 **Now Playing & Upcoming** — What's in theatres and what's coming next
- ⭐ **Star Ratings** — Visual star ratings with emoji for every movie
- 🎨 **Color-coded Embeds** — Gold for popular, red for top rated, green for trending
- ⚡ **Pagination Buttons** — First, Previous, Next, Last navigation on all list commands
- ⏳ **Loading Indicators** — Visual loading states while fetching from TMDB
- 🚫 **Cooldown System** — Per-user rate limiting on all commands
- ❌ **Graceful Errors** — Friendly error messages for invalid IDs and API failures

---

## Commands

| Command | Description | Example |
|---------|-------------|---------|
| `/search <title>` | Search movies by title | `/search Inception` |
| `/popular` | Top popular movies right now | `/popular` |
| `/trending` | Trending movies today | `/trending` |
| `/toprated` | Greatest movies of all time | `/toprated` |
| `/movie <id>` | Full details for a movie by TMDB ID | `/movie 27205` |
| `/watchlist add <id>` | Add a movie to your watchlist | `/watchlist add 27205` |
| `/watchlist view` | View your saved watchlist | `/watchlist view` |
| `/watchlist remove <id>` | Remove a movie from your watchlist | `/watchlist remove 27205` |
| `/recommend <genre>` | Movies by genre name | `/recommend Horror` |
| `/nowplaying` | Movies currently in theatres | `/nowplaying` |
| `/upcoming` | Upcoming movie releases | `/upcoming` |
| `/help` | All commands with descriptions | `/help` |

---

## Getting Started

### 1. Create a Discord Application

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications)
2. Click **New Application** and name it
3. Navigate to **Bot** → **Add Bot**
4. Enable **Message Content Intent** under Privileged Gateway Intents
5. Copy your **Bot Token**
6. Under **OAuth2 → URL Generator**, select `bot` and `applications.commands` scopes
7. Select the bot permissions you need, generate the URL, and invite the bot to your server

### 2. Get a TMDB API Key

1. Create a free account at [themoviedb.org](https://www.themoviedb.org/)
2. Go to **Settings → API**
3. Request an API key (select Developer)
4. Copy your **API Key (v3 auth)**

### 3. Set Up the Project

```bash
git clone https://github.com/mdryaan/cinevault-bot.git
cd cinevault-bot

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
```

Edit `.env` and fill in your credentials:

```
DISCORD_TOKEN=your_discord_bot_token
TMDB_API_KEY=your_tmdb_api_key
```

### 4. Run the Bot

```bash
python main.py
```

You should see:
```
[CineVault] Logged in as CineVault#1234 (ID: ...)
[CineVault] Connected to 1 guild(s)
[CineVault] Bot is ready and watching movies 🍿
```

---

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `DISCORD_TOKEN` | Your Discord bot token from the Developer Portal | ✅ Yes |
| `TMDB_API_KEY` | Your TMDB API key (v3) | ✅ Yes |

---

## Tech Stack

| Technology | Version | Purpose |
|-----------|---------|---------|
| Python | 3.10+ | Runtime |
| discord.py | 2.3.2 | Discord API wrapper |
| aiohttp | 3.9.1 | Async HTTP requests to TMDB |
| python-dotenv | 1.0.0 | Environment variable loading |
| TMDB API | v3 | Movie data source |

---

## Architecture

```mermaid
graph TD
    A[main.py] --> B[CineVaultBot]
    B --> C[bot/events.py]
    B --> D[bot/errors.py]
    B --> E[Cogs Layer]
    E --> F[cogs/search.py]
    E --> G[cogs/popular.py]
    E --> H[cogs/trending.py]
    E --> I[cogs/toprated.py]
    E --> J[cogs/movie.py]
    E --> K[cogs/watchlist.py]
    E --> L[cogs/recommend.py]
    E --> M[cogs/nowplaying.py]
    E --> N[cogs/upcoming.py]
    E --> O[cogs/help.py]
    F --> P[api/tmdb.py]
    G --> P
    H --> P
    I --> P
    J --> P
    K --> P
    L --> P
    M --> P
    N --> P
    P --> Q[api/endpoints.py]
    P --> R[api/models.py]
    F --> S[utils/embeds.py]
    F --> T[utils/pagination.py]
    S --> U[utils/formatter.py]
    S --> V[utils/constants.py]
    K --> W[data/watchlists.json]
```

---

## Project Structure

```
cinevault-bot/
├── .env                    # Secret credentials (never commit)
├── .env.example            # Template for environment variables
├── .gitignore
├── requirements.txt
├── README.md
├── CONTRIBUTING.md
├── main.py                 # Entry point
├── bot/
│   ├── client.py           # Bot class, cog loader
│   ├── events.py           # on_ready, on_guild_join
│   └── errors.py           # Global error handler
├── cogs/                   # One file per command group
│   ├── search.py
│   ├── popular.py
│   ├── trending.py
│   ├── toprated.py
│   ├── movie.py
│   ├── watchlist.py
│   ├── recommend.py
│   ├── nowplaying.py
│   ├── upcoming.py
│   └── help.py
├── api/
│   ├── tmdb.py             # Async TMDB HTTP client
│   ├── endpoints.py        # URL constants and builders
│   └── models.py           # Movie, MovieDetail, CastMember dataclasses
├── utils/
│   ├── embeds.py           # Discord embed builder
│   ├── pagination.py       # Pagination button view
│   ├── formatter.py        # Text formatting helpers
│   └── constants.py        # Colors, emoji, config
└── data/
    └── watchlists.json     # Per-user watchlist storage
```

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to set up the dev environment, add new commands, and submit pull requests.

---

## License

This project is licensed under the [MIT License](LICENSE).

Copyright (c) 2026 **Md Raiyan**
