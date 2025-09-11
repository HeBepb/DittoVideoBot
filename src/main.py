#! /usr/bin/env python3
# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from telegram.error import NetworkError

from parser import get_urls, get_authority
from worker import process


async def process_url(url, message):
    webcite = get_authority(url)

    try:
        file_mp4 = await process(url)
    except IndexError:
        await message.reply_text(
            f'Не удалось скачать видео.\nСмотреть на {webcite}: '
            f'<a href="{url}">ссылка</a>',
            parse_mode='html',
        )
        return

    try:
        await message.reply_video(
            video=file_mp4,
            caption=f'Смотреть на {webcite}: <a href="{url}">ссылка</a>',
            parse_mode='html',
            supports_streaming=True,
        )
    except NetworkError as e:
        await message.reply_text(f'Ошибка: {e}')

async def work(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.message
    text_in = message.text

    urls = [url for url in get_urls(text_in)]
    count = len(urls)

    if count == 0:
        text_out = 'Не вижу ссылку. Где ссылка?'
    elif count == 1:
        text_out = 'Вижу ссылку.'
    elif count < 5:
        text_out = f'Вижу {count} ссылки.'
    else:
        text_out = f'Вижу {count} ссылок.'

    if count != 0:
        text_out += '\nОбработка ...'

    await message.reply_text(text_out)

    if count == 0:
        return

    for url in urls:
        await process_url(url, message)

    await message.reply_text('Обработка завершена.')

def main() -> None:
    with open('.token') as f:
        token = f.read(46)
    del f
    app = ApplicationBuilder().token(token).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, work))
    app.run_polling()

if __name__ == '__main__':
    main()
