# -*- coding: utf-8 -*-
import re

# RFC 3986 defines very complex URL requirements.
# Simplified variant for that task.
URL_RE = re.compile(
    'https?://[a-z0-9~!@#$%^&*()_+=./?-]+',
    re.IGNORECASE
)

def get_urls(msg):
    for match in re.finditer(URL_RE, msg):
        yield match.group()

def get_authority(url):
    try:
        # Converts 'https://www.youtube.com/foo/bar' to 'Youtube'
        a = url.split('/')[2].split('.')[-2].capitalize()
    except IndexError:
        # Context: 'Смотреть на сайте: ссылка'
        return 'сайте'

    # Fix URL like 'https://youtu.be/foo?si=bar'
    if a == 'Youtu':
        a = 'Youtube'

    return a
