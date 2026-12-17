from __future__ import annotations

import logging
import os
from logging.handlers import RotatingFileHandler

import discord
from beacon import BeaconAutoShardedBot

from .config import LOGGING_DEBUG_MODE


def setup_mobile_gateway():
    _original_send_as_json = discord.gateway.DiscordWebSocket.send_as_json

    async def mobile_send_as_json(self, data):
        if isinstance(data, dict) and data.get('op') == 2:
            properties = data.setdefault('d', {}).setdefault('properties', {})
            properties['$browser'] = 'Discord Android'
            properties['$device'] = 'Discord Android'
            properties['$os'] = 'Android'
            properties['browser'] = 'Discord Android'
            properties['device'] = 'Discord Android'
            properties['os'] = 'Android'

        await _original_send_as_json(self, data)

    discord.gateway.DiscordWebSocket.send_as_json = mobile_send_as_json

def setup_logger() -> logging.Logger:
    logger = logging.getLogger("discord")
    if LOGGING_DEBUG_MODE:
        logger.setLevel(logging.DEBUG)
        print("Running logger in DEBUG mode")
    else:
        logger.setLevel(logging.INFO)
        print("Running logger in PRODUCTION mode")
    
    log_path = os.path.join(os.getcwd(), "discord.log")
    handler = RotatingFileHandler(
        filename=log_path,
        encoding="utf-8",
        mode="a",
        maxBytes=1 * 1024 * 1024,
        backupCount=5
    )
    log_format = '%(asctime)s||%(levelname)s: %(message)s'
    date_format = '%H:%M:%S %d-%m'
    formatter = logging.Formatter(log_format, datefmt=date_format)
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger

def create_bot(cogs_path: str = "src/jasonduval/cogs") -> BeaconAutoShardedBot:
    setup_mobile_gateway()
    logger = setup_logger()
    
    intents = discord.Intents.default()
    intents.message_content = True
    
    bot = BeaconAutoShardedBot(
        cogs_path=cogs_path,
        intents=intents,
        minimal_caching=True,
        accent_colour=discord.Colour(0xCFA176),
        bot_logger=logger
    )
    return bot
