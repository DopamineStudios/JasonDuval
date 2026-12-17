import pytest

from jasonduval.cogs.ok import ReplyDeck


def test_reply_deck_initialization():
    deck = ReplyDeck(["hello", "world"])
    assert deck.remaining == 2

@pytest.mark.asyncio
async def test_reply_deck_draw():
    deck = ReplyDeck(["only_one"])
    reply = await deck.draw()
    assert reply == "only_one"
