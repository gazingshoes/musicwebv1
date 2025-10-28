musicplayer/
│
├── main.py             # ini buat start program, main file
│
├── modules/
│   ├── __init__.py     # file python ini bakalan jadi modul "__...__"
│   ├── app_player.py   # ini ada class MusicPlayer (GUI nya)
│   ├── media.py        # nampung class Song sama Media (pakai inheritance)
│   └── user.py         # nampung class User
│   └── file_handler.py # save / load function (files & exception)
│
├── data/
│   ├── playlists/      # user generated playlist di tampung di sini (.txt)
│   │   └── example.txt
│   └── users/          # nyimpen user profile di sini
│       └── guest.user
│
└── music/              # taruh lagu mp3 disini
    ├── song1.mp3
    └── song2.mp3