import asyncio
import os
from flask import Flask
from threading import Thread
from telethon import TelegramClient, functions
from telethon.tl.functions.photos import DeletePhotosRequest
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

# Flask для Render (порт)
app = Flask(__name__)

@app.route('/')
def index():
    return 'Bot is running!'

def run_flask():
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)

# Данные из переменных среды
api_id = int(os.getenv('API_ID'))
api_hash = os.getenv('API_HASH')
bot_token = os.getenv('BOT_TOKEN')

# Настройки аватара
font_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
img_size = (400, 400)

async def update_avatar(client):
    photos = await client.get_profile_photos('me')
    if photos:
        await client(DeletePhotosRequest(photos))
    time_now = datetime.now().strftime('%H:%M')
    img = Image.new('RGB', img_size, (240, 240, 240))
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(font_path, 120)
    w, h = draw.textsize(time_now, font)
    draw.text(((img_size[0] - w) // 2, (img_size[1] - h) // 2), time_now, font=font, fill=(0, 0, 0))
    img.save('avatar.png')
    file = await client.upload_file('avatar.png')
    await client(functions.photos.UploadProfilePhotoRequest(file=file))
    print(f'✅ Аватар обновлён: {time_now}')

async def bot_main():
    client = TelegramClient('bot', api_id, api_hash)
    await client.start(bot_token=bot_token)
    while True:
        await update_avatar(client)
        await asyncio.sleep(60)

def start_bot():
    asyncio.run(bot_main())

if __name__ == '__main__':
    Thread(target=run_flask).start()
    start_bot()
