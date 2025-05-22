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
        print("[CineVault] ERROR: DISCORD_TOKEN is not set in your .env file", file=sys.stderr)
        sys.exit(1)

    print("[CineVault] Starting bot...")
    async with bot:
        await bot.start(token)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[CineVault] Shutting down gracefully")
