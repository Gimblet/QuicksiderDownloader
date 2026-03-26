# QUICKSIDER DOWNLOADER

This project is a dependency light simple cli application that aims to ease the chore of downloading music albums 
at khinsider while being short enough so anyone can read it or modify it to their liking in a glimpse.

## How to use
Make sure you have Python and uv installed.
In case you don't have uv installed, you can Install it from their official [website](https://pypi.org/project/uv/)

Clone the repo and run the following commands:

Install python dependencies:
```` shell
uv sync
````
Run the CLI application:
``` shell
uv run python main.py
```

Then look for the link of the album you want to download.
For example, if you want to download the Persona 5 Album: https://downloads.khinsider.com/game-soundtracks/album/persona-5

The application will ask you to paste the link.

Once the album is identified, the application will ask you to choose the quality you wish to download.

Type 0 for mp3 or type 1 for flac.

The album will start to be downloaded. Wait until the application tells you that is done. Then look for the album in 
your download folder and Enjoy!

### Dependencies 

- Python 3.13 (Lower may work)
- UV (Python dependency manager)

### Python Dependencies

- requests
- bs4

### Notes

- This application is NOT an official way to download music from khinsider. I am in no way affiliated with khinsider.

- Contributions are welcomed.
