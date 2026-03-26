import requests
from pathlib import Path
from bs4 import BeautifulSoup
import urllib.parse

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Referer": "https://downloads.khinsider.com"
}

Album = ""
Quality = 0
FirstTime = 0


def lookout_url(url):
    try:
        session = requests.Session()
        request = session.get(
            url,
            headers=headers,
        )
        if request.status_code == 200:
            content = BeautifulSoup(request.content, 'html.parser')
            title = content.find('h2').text
            print("You are going to download : " + title)

            global Album
            Album = title.replace(" ", "-")

            raw_links = [link['href'] for link in content.find('table', id="songlist").find_all('a', href=True)]
            unduplicated_list = []
            for raw_link in raw_links:
                if raw_link not in unduplicated_list:
                    unduplicated_list.append(raw_link)
            locate_song_urls(unduplicated_list)
        else:
            raise ConnectionError()
    finally:
        pass


def locate_song_urls(url_list):
    try:
        for url in url_list:
            session = requests.Session()
            request = session.get(
                "https://downloads.khinsider.com" + url,
                headers=headers,
            )
            if request.status_code == 200:
                content = BeautifulSoup(request.content, 'html.parser')
                links = content.find('div', id="pageContent").find_all('a')
                seek_each_song(links)
    finally:
        print("All songs finished downloading. I recommend using MusicBrainz Picard for correcting/adding metadata")


def seek_each_song(links):
    collected_songs = []
    for link in links:
        link_str = str(link.get('href', ''))
        if link_str.endswith('.mp3') or link_str.endswith('.flac') or link_str.endswith('.m4a'):
            collected_songs.append(link_str)

    get_download_options(collected_songs)


def get_download_options(song_urls):
    global FirstTime

    if FirstTime == 0:
        print("Downloading now, do not close this window/terminal.")
        FirstTime = 1

    remove_repeated = []

    for song in song_urls:
        if song not in remove_repeated:
            remove_repeated.append(song)

    songs = [
        [],
        []
    ]

    for song in remove_repeated:
        if song.endswith('.mp3'):
            songs[0].append(song)
        elif song.endswith('.flac') or song.endswith('.m4a'):
            songs[1].append(song)

    global Quality
    download_songs(songs, Quality)


def download_songs(songs, quality):
    try:
        path = Path.home() / "Downloads" / Album
        path.mkdir(parents=True, exist_ok=True)
        for song in songs[quality]:
            decoded_url = urllib.parse.unquote_plus(song)
            full_url = urllib.parse.urljoin("https://downloads.khinsider.com", decoded_url)
            session = requests.Session()
            request = session.get(
                full_url,
                headers=headers,
            )
            if request.status_code == 200:
                with open(path / decoded_url.split('/')[-1], 'wb') as file:
                    file.write(request.content)
                    print(decoded_url + " successfully downloaded.")
            else:
                print(f"Error {request.status_code}: {full_url}")
    except Exception as e:
        print("Error" + str(e))


def main():
    print("Welcome to Khinsider Downloader")
    print("Note: The Url must be a top level album."
          " Example: https://downloads.khinsider.com/game-soundtracks/album/disco-elysium-official-soundtrack-2019")
    url = input("Enter the album url: ")
    global Quality
    Quality = int(input("Enter the quality you wish to download the songs. (Verify your album available quality before typing)\n" 
                        "   For MP3 type 0\n"
                        "   For FLAC or M4A type 1\n"
                        "Type a number : "))
    lookout_url(url)


main()
