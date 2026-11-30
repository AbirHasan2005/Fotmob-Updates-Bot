# (c) @AbirHasan2005

import aiohttp
import asyncio
import datetime
from pyrogram import Client
from pyrogram.types import Message
from configs import Config
from core.send_msg import SendMessage, EditMessage

MessagesDB = {}

API_URL = "https://www.fotmob.com/api/data/matches"


async def GetData(date: str):
    async with aiohttp.ClientSession(headers={"User-Agent": "Mozilla/5.0"}) as session:
        async with session.get(API_URL, params={"date": date, "timezone": "UTC"}) as resp:
            resp.raise_for_status()
            return await resp.json(content_type=None)


def BuildText(league_name: str, match: dict, status: str, reason: str = ""):
    status_data = match.get("status", {})
    score = status_data.get("scoreStr", "")
    if score == "":
        score = f"{match['home'].get('score', 0)} - {match['away'].get('score', 0)}"
    teams = f"**Teams:** `{match['home']['name']}`  __VS__  `{match['away']['name']}`\n\n"
    head = f"**League Name:** `{league_name}`\n\n" \
           f"**Match Date:** `{match.get('time', '')}`\n\n"
    if status == "Started":
        live_time = status_data.get("liveTime", {}).get("long", "")
        return head + \
            f"**Match Status:** `{status}`\n\n" \
            f"**Time Passed:** `{live_time}`\n\n" + \
            teams + f"**Score:** `{score}`"
    if status == "Cancelled":
        status = f"{status}\n\n**Reason:** `{reason}`\n\n"
    else:
        status = f"`{status}`"
    return head + f"**Match Status:** {status}\n\n" + teams + f"**Score:** `{score}`"


async def HandleMatch(bot: Client, league_name: str, match: dict, updates_channel_id: int):
    status_data = match.get("status", {})
    match_id = match["id"]
    # Decide the state from this match only. Values must not carry over from the previous match.
    if status_data.get("cancelled", False):
        status = "Cancelled"
    elif status_data.get("finished", True):
        status = "Finished"
    elif status_data.get("started", False) and status_data.get("ongoing", False):
        status = "Started"
    else:
        return
    if status == "Started":
        text = BuildText(league_name, match, status)
        if MessagesDB.get(match_id) is None:
            MessagesDB[match_id] = await SendMessage(bot, text, updates_channel_id)
            print("Sleeping 5s ...")
            await asyncio.sleep(5)
        else:
            await EditMessage(MessagesDB[match_id], text)
    elif MessagesDB.get(match_id) is not None:
        reason = status_data.get("reason", {}).get("long", "")
        await EditMessage(MessagesDB[match_id], BuildText(league_name, match, status, reason))
        # The match is over, so stop editing it every minute.
        MessagesDB.pop(match_id, None)


async def GetLiveStatus(bot: Client, updates_channel_id: int):
    while True:
        print("Getting Data ...")
        now = datetime.datetime.utcnow()
        # Yesterday as well, so a match that runs past midnight UTC still gets its final update.
        for date in (now - datetime.timedelta(days=1), now):
            try:
                data = await GetData(date.strftime("%Y%m%d"))
            except Exception as e:
                print(f"Failed to get data: {e!r}")
                continue
            print("Loading Data ...")
            for league in data.get("leagues", []):
                if Config.LEAGUE_IDS and league.get("id") not in Config.LEAGUE_IDS:
                    continue
                for match in league.get("matches", []):
                    try:
                        await HandleMatch(bot, league.get("name", ""), match, updates_channel_id)
                    except Exception as e:
                        print(f"Failed to update match {match.get('id')}: {e!r}")
        print("Sleeping 60s ...")
        await asyncio.sleep(60)
