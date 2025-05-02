# Contributing to CineVault Bot

Thanks for your interest in contributing. This guide will get you up and running quickly.

---

## Dev Environment Setup

```bash
git clone https://github.com/mdryaan/cinevault-bot.git
cd cinevault-bot

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
```

Fill in `.env` with your own Discord bot token and TMDB API key before running anything.

```bash
python main.py
```

---

## Adding a New Cog / Command

Every command lives in its own file under `cogs/`. Here's the pattern:

**1. Create `cogs/mycommand.py`:**

```python
import discord
from discord import app_commands
from discord.ext import commands
from bot.client import CineVaultBot
from utils.embeds import EmbedBuilder


class MyCommand(commands.Cog):
    def __init__(self, bot: CineVaultBot):
        self.bot = bot

    @app_commands.command(name="mycommand", description="What this command does")
    @app_commands.checks.cooldown(1, 5.0, key=lambda i: i.user.id)
    async def mycommand(self, interaction: discord.Interaction):
        await interaction.response.send_message(embed=EmbedBuilder.loading("Fetching data"))
        # your logic here
        await interaction.edit_original_response(embed=some_embed)


async def setup(bot: CineVaultBot):
    await bot.add_cog(MyCommand(bot))
```

**2. Register it in `bot/client.py`:**

Add `"cogs.mycommand"` to the `cog_modules` list inside `setup_hook`.

**3. Add it to the help embed in `cogs/help.py`.**

**4. Document it in `README.md` under the Commands table.**

---

## Adding New TMDB Endpoints

All TMDB API access goes through `api/tmdb.py`. Add new endpoint URL constants to `api/endpoints.py`, then add the corresponding async method to the `TMDBClient` class.

If the endpoint returns a new data shape, add a dataclass to `api/models.py` following the same `from_dict` classmethod pattern.

---

## Code Style Rules

- Python 3.10+ syntax only — use `list[int]` not `List[int]`, `str | None` not `Optional[str]` where appropriate
- Async/await throughout — never use blocking I/O
- No comments, no docstrings, no TODO markers
- Snake case for functions and variables, PascalCase for classes
- All TMDB responses go through `api/models.py` dataclasses before being used in cogs
- All Discord embeds are built in `utils/embeds.py` — no raw `discord.Embed()` in cog files unless justified
- One cog per file, one primary slash command (or group) per cog
- Always add `@app_commands.checks.cooldown` to prevent spam
- Never store secrets in code — always use `.env`

---

## Pull Request Guidelines

- Branch off `main` with a descriptive name: `feat/new-command`, `fix/pagination-bug`, `docs/readme-update`
- Keep commits focused and atomic — one logical change per commit
- Write commit messages in the format: `type(scope): short description`
  - Types: `feat`, `fix`, `refactor`, `docs`, `chore`, `style`
  - Example: `feat(cogs): add actor search command`
- Open a PR against `main` with a clear description of what changed and why
- PRs that add new commands must include the command documented in `README.md`
- Make sure the bot starts and your command works before submitting

---

## Reporting Issues

Open an issue with:
- What you expected to happen
- What actually happened
- Steps to reproduce
- Your Python version and OS
