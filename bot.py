import os
from pyrogram import Client, filters

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))
DB_PATH = os.getenv("DB_PATH", "movies.db")

app = Client("movies-bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.private & filters.forwarded)
async def save_movie(client, message):
    if message.forward_from_chat:
        return
    text = message.caption or message.text or "No Title"
    with open(DB_PATH, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    await message.reply("✅ Movie saved!")

@app.on_message(filters.private & filters.text)
async def search_movie(client, message):
    query = message.text.strip().lower()
    if not query:
        return
    if not os.path.exists(DB_PATH):
        await message.reply("⚠️ No movies saved yet.")
        return
    with open(DB_PATH, "r", encoding="utf-8") as f:
        movies = f.readlines()
    results = [m.strip() for m in movies if query in m.lower()]
    if results:
        await message.reply("\n".join(results[:20]))
    else:
        await message.reply("❌ No match found.")

if __name__ == "__main__":
    app.run()
