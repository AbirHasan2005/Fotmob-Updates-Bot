# Fotmob-Bot
A very simple Telegram Bot which will update ongoing matches of [Fotmob](https://www.fotmob.com/) in a channel.

### Demo Channel
<a href="https://t.me/Fotmob_Updates"><img src="https://img.shields.io/badge/Demo-Telegram%20Channel-blue.svg?logo=telegram"></a>

## Configs
- `API_ID` - Get this from [@TeleORG_Bot](https://t.me/TeleORG_Bot)
- `API_HASH` - Get this from [@TeleORG_Bot](https://t.me/TeleORG_Bot)
- `BOT_TOKEN` - Get this from [@BotFather](https://t.me/BotFather)
- `STATUS_UPDATE_CHANNEL_ID` - A Telegram Channel ID where bot will send updates or matches.
- `LEAGUE_IDS` - (Optional) Comma separated [Fotmob](https://www.fotmob.com/) league ids to post, for example `55` for Serie A or `47,55` for Premier League and Serie A. The id is in the league page URL (`fotmob.com/leagues/55/...`). Leave empty to post all leagues.

### Host on Heroku
Just press the below button to deploy to [heroku](https://heroku.com).

[![Deploy](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/AbirHasan2005/Fotmob-Updates-Bot)

### Host on Replit
Just press below button to host on [replit](https://replit.com).

[![replit](https://www.vectorlogo.zone/logos/replit/replit-ar21.svg)](https://replit.com/github/AbirHasan2005/Fotmob-Updates-Bot)

### Host Locally (Linux)
```shell
git clone https://github.com/AbirHasan2005/Fotmob-Updates-Bot.git
cd Fotmob-Updates-Bot
pip3 install -r requirements.txt
```
Now set your configs in `sample_configs.env` and rename to `configs.env`
```shell
mv sample_configs.env configs.env
python3 main.py
```

### Support Group
<a href="https://t.me/DevsZone"><img src="https://img.shields.io/badge/Telegram-Join%20Telegram%20Group-blue.svg?logo=telegram"></a>

## Follow on
<p><a href="https://github.com/AbirHasan2005"><img src="https://img.shields.io/badge/GitHub-Follow%20on%20GitHub-inactive.svg?logo=github" alt="github"></a></p>
<p><a href="https://twitter.com/AbirHasan2005"><img src="https://img.shields.io/badge/Twitter-Follow%20on%20Twitter-informational.svg?logo=twitter" alt="twitter"></a></p>
<p><a href="https://facebook.com/AbirHasan2005"><img src="https://img.shields.io/badge/Facebook-Follow%20on%20Facebook-blue.svg?logo=facebook" alt="facebook"></a></p>
<p><a href="https://instagram.com/AbirHasan2005"><img src="https://img.shields.io/badge/Instagram-Follow%20on%20Instagram-important.svg?logo=instagram" alt="instagram"></a></p>
