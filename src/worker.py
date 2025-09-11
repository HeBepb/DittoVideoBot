# -*- coding: utf-8 -*-
import os
import random
import string

from ffmpeg import FFmpeg
from yt_dlp_proxy import YtDLPProxy


def download(url, video_dir):
    # Assume ../proxy.json exists
    os.symlink('../proxy.json', 'proxy.json')

    # Assumes proxy.json file in ./
    YtDLPProxy.execute(args=[url], yt_dlp_path=None)

    os.unlink('proxy.json')

    # Assumes one file in ./
    # IndexError if there are no files.
    video_file = os.listdir()[0]
    return video_file

def convert(in_path, out_path):
    FFmpeg().option('y').input(in_path).output(out_path).execute()

async def process(url):
    video_dir = '_' + ''.join(random.choices(string.ascii_lowercase, k=8))
    os.mkdir(video_dir)
    os.chdir(video_dir)

    try:
        video_file = download(url, video_dir)

        index_ext = video_file.rfind('.') + 1
        video_ext = video_file[index_ext:]

        if video_ext != 'mp4':
            video_mp4 = video_file[:index_ext] + 'mp4'
            convert(video_file, video_mp4)
            video_file = video_mp4

    finally:
        os.chdir('..')

    return video_dir + '/' + video_file
