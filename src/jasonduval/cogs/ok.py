import asyncio
import random
import time

import discord
from discord.ext import commands

REPLIES = [
    "yeah",
    "ok {name}",
    "yh hm",
    "ok.",
    "yh ok",
    "uh huh ok",
    "yeah ok",
    "that right?",
]


class ReplyDeck:
    """Maintains a centralized shuffled deck of replies with boundary-aware reshuffling."""

    def __init__(self, items: list[str], rng: random.Random | None = None):
        if not items:
            raise ValueError("REPLIES must contain at least one item.")
        self.items = list(items)
        self.rng = rng if rng is not None else random.Random()
        self._lock = asyncio.Lock()
        self._deck: list[str] = []
        self._last_item: str | None = None
        self._refill()

    def _refill(self) -> None:
        if len(self.items) == 1:
            self._deck = list(self.items)
            self._last_item = self._deck[-1]
            return

        candidate = list(self.items)
        while True:
            self.rng.shuffle(candidate)
            if self._last_item is None or candidate[0] != self._last_item:
                break

        self._deck = candidate
        self._last_item = candidate[-1]

    async def draw(self) -> str:
        async with self._lock:
            if not self._deck:
                self._refill()
            return self._deck.pop()

    @property
    def remaining(self) -> int:
        return len(self._deck)


class JasonDuval(commands.Cog):
    def __init__(self, bot: commands.Bot, reply_deck: ReplyDeck | None = None):
        self.bot = bot
        self.channel_cooldowns: dict[int, float] = {}
        self.cooldown_seconds = 27.0
        self.reply_deck = reply_deck if reply_deck is not None else ReplyDeck(REPLIES)

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if not self.bot.is_ready():
            return
        if message.author.bot or not message.guild:
            return

        ctx = await self.bot.get_context(message)
        if ctx.valid:
            return

        now = time.monotonic()
        last_triggered = self.channel_cooldowns.get(message.channel.id, 0.0)
        if now - last_triggered < self.cooldown_seconds:
            return

        if random.randint(1, 69) == 1:
            self.channel_cooldowns[message.channel.id] = now
            raw_reply = await self.reply_deck.draw()
            reply = raw_reply.format(name=message.author.display_name.lower())
            try:
                await message.reply(
                    reply,
                    mention_author=True,
                    allowed_mentions=discord.AllowedMentions.none(),
                )
            except discord.HTTPException:
                pass


async def setup(bot: commands.Bot):
    await bot.add_cog(JasonDuval(bot))
