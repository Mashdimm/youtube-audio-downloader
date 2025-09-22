import yt_dlp

def download_audio(url, output_path="downloads"):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'noplaylist': True,

    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
if __name__ == '__main__':
    video_url = input("Введите ссылку на YouTube-видео: ")
    download_audio(video_url)
