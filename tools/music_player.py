import yt_dlp
import webbrowser


def play_song(song_name):
    try:
        # Search first result on YouTube
        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            result = ydl.extract_info(f"ytsearch1:{song_name}", download=False)

        if not result or 'entries' not in result:
            return "Song not found."

        video = result['entries'][0]
        video_url = video['webpage_url']

        # Add autoplay parameter
        autoplay_url = video_url + "&autoplay=1"

        webbrowser.open(autoplay_url)

        return f"Playing {video['title']}"

    except Exception as e:
        print("MUSIC ERROR:", e)
        return "Failed to play song."