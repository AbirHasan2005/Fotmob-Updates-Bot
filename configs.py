# (c) @AbirHasan2005

import os
from dotenv import load_dotenv

load_dotenv("configs.env")


class Config(object):
    API_ID = int(os.environ.get("API_ID") or "123")
    API_HASH = os.environ.get("API_HASH", "")
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
    STATUS_UPDATE_CHANNEL_ID = int(os.environ.get("STATUS_UPDATE_CHANNEL_ID") or "-100")
    # Optional. Comma separated Fotmob league ids to post, e.g. "55" for Serie A. Empty means all leagues.
    LEAGUE_IDS = {int(i) for i in os.environ.get("LEAGUE_IDS", "").replace(" ", "").split(",") if i}
