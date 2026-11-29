from telethon import TelegramClient, events
import os
from telethon.sessions import StringSession
from dotenv import load_dotenv
import asyncio

load_dotenv()

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
session = "autosave"
string_session = os.getenv("STRING_SESSION")

client = TelegramClient(
    StringSession(string_session),
    api_id,
    api_hash
)



@client.on(events.NewMessage)
async def auto(event):

    # Only private messages
    if not event.is_private:
        return

    # Ignore messages without media
    if not event.media:
        return

    try:
        # Download media (photo, video, GIF, document, etc.)
        path = await event.download_media()

        if not path:
            return

        # Send media to Saved Messages
        await client.send_file(
            "@ITypeUDie",
            path,
            caption=event.message.message or "",
            silent=True
        )

        print(f"Saved media: {path}")

        # Delete temporary file
        if os.path.exists(path):
            os.remove(path)

    except Exception as e:
        print(f"Error: {e}")


async def main():
    print("Running...")
    await client.start()
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())
