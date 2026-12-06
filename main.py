from pathlib import Path

from pyrogram import Client

from config_data.config import Config, load_config

config: Config = load_config()
users_settings_path: Path = Path.cwd() / "users" / "users_settings.json"

if config.proxy:
    proxy = {
        "scheme": "socks5",
        "hostname": "127.0.0.1",
        "port": 2080,
    }
else:
    proxy = None

userbot = Client(
    "my_userbot",
    config.tg_userbot.api_id,
    config.tg_userbot.api_hash,
    no_updates=True,
    proxy=proxy,
)

bot = Client(
    "my_bot",
    config.tg_bot.api_id,
    config.tg_bot.api_hash,
    config.tg_bot.bot_token,
    plugins={"root": "plugins"},
    proxy=proxy,
)


if __name__ == "__main__":
    bot.run()
