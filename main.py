import asyncio
import traceback

from jasonduval.core.bot import create_bot
from jasonduval.core.config import TOKEN

bot = create_bot()

def main():
    if not TOKEN:
        raise SystemExit("ERROR: Set DISCORD_TOKEN in a .env in root folder.")

    async def main_async():
        try:
            async with bot:
                await bot.start(TOKEN)
        except Exception as e:
            print(f"ERROR: Failed to start the bot: {e}")
            traceback.print_exc()

    asyncio.run(main_async())

if __name__ == "__main__":
    main()
