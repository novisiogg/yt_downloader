import os
from pathlib import Path
import yt_dlp
import imageio_ffmpeg

def get_options(choice):
    """returns the yt-dlp configuration based on user choice."""
    system_downloads_dir = os.path.join(Path.home(), "Downloads")
    
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
    
    base_options = {
        'outtmpl': os.path.join(system_downloads_dir, '%(title)s.%(ext)s'),
        'noplaylist': True,
        'ffmpeg_location': ffmpeg_path,
    }

    if choice == '1':
        base_options.update({
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
        })
    elif choice == '2':
        base_options.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    elif choice == '3':
        base_options.update({
            'format': 'bestvideo+bestaudio/best',
            'postprocessors': [
                {
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                },
                {
                    'key': 'FFmpegVideoConvertor',
                    'preferedformat': 'mp4',
                }
            ],
            'keepvideo': True,
        })
    
    return base_options

def download_media():
    print("--- youtube downloader ---")
    url = input("enter the youtube url: ").strip()
    
    print("\nwhat would you like to download")
    print("1. video (with audio embedded)")
    print("2. audio only (MP3)")
    print("3. both (separate video and MP3 files)")
    choice = input("enter choice (1/2/3): ").strip()

    if choice not in ['1', '2', '3']:
        print("invalid choice.")
        return

    ydl_opts = get_options(choice)

    print("\nstarting download... please wait.")
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\ndownload completed successfully! check your 'downloads' folder.")
    except Exception as e:
        print(f"\nan error occurred: {e}")

if __name__ == "__main__":
    download_media()