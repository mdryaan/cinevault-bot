import asyncio
import os
import sys
from dotenv import load_dotenv
from bot.client import CineVaultBot

load_dotenv()


async def main():
    bot = CineVaultBot()

    await bot.load_extension("bot.events")
    await bot.load_extension("bot.errors")

    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN is not set in your .env file")

    async with bot:
        await bot.start(token)


if __name__ == "__main__":
    asyncio.run(main())
