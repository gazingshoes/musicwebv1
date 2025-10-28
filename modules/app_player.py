import customtkinter as ctk
from tkinter import messagebox
import pygame
import os

# --- Module Imports ---
# We assume 'media.py' now contains both Song and Album classes
# We assume 'file_handler.py' has functions to load/save the whole library
from .media import Song, Album
# from .file_handler import load_full_library, save_full_library


class MusicPlayer:
    """
    This is the main application CLASS.
    It now uses customtkinter for a modern, 'Spotify-like' UI
    and is architected to be album-oriented.
    """
    def __init__(self, root: ctk.CTk):
        self.root = root
        self.root.title("PyTune")
        self.root.geometry("850x600") # A larger, more modern window size

        # --- Initialize Pygame Mixer ---
        pygame.mixer.init()
        
        # --- Core Attributes (Data) ---
        # This is our main 'database', a LIST of Album OBJECTS
        self.library = [] 
        
        # These track the current state
        self.current_album: Album | None = None
        self.current_song_list: list[Song] = [] # A LIST of Song OBJECTS
        self.current_song: Song | None = None
        self.__is_playing = False # A private BOOLEAN DATA TYPE

        # --- UI Layout (Spotify-style) ---
        # Configure the main window grid
        self.root.grid_rowconfigure(0, weight=1) # Main content row
        self.root.grid_rowconfigure(1, weight=0) # Controls row (fixed height)
        self.root.grid_columnconfigure(0, weight=0) # Album list (fixed width)
        self.root.grid_columnconfigure(1, weight=1) # Song list (flexible width)

        # 1. Left Frame (Album Library)
        self.left_frame = ctk.CTkFrame(self.root, width=250, corner_radius=0)
        self.left_frame.grid(row=0, column=0, sticky="nsw", rowspan=2)

        # 2. Main Frame (Song List)
        self.main_frame = ctk.CTkFrame(self.root, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew")

        # 3. Bottom Controls Frame
        self.controls_frame = ctk.CTkFrame(self.root, height=100, corner_radius=0)
        self.controls_frame.grid(row=1, column=1, sticky="nsew")

        # --- Populate UI Widgets ---
        self._create_library_widgets()
        self._create_song_list_widgets()
        self._create_control_widgets()

        # --- Load Data ---
        # This FUNCTION call starts the process
        self.populate_library_from_data()

    # --- Widget Creation FUNCTIONS ---

    def _create_library_widgets(self):
        """Populates the left-hand album library frame."""
        self.library_label = ctk.CTkLabel(self.left_frame, text="My Library", font=ctk.CTkFont(size=18, weight="bold"))
        self.library_label.pack(pady=10)
        
        self.album_list_frame = ctk.CTkScrollableFrame(self.left_frame, width=220)
        self.album_list_frame.pack(fill="y", expand=True, padx=10, pady=10)

    def _create_song_list_widgets(self):
        """Populates the main song list frame."""
        self.current_album_label = ctk.CTkLabel(self.main_frame, text="Select an Album", font=ctk.CTkFont(size=20, weight="bold"))
        self.current_album_label.pack(pady=15)
        
        self.song_list_frame = ctk.CTkScrollableFrame(self.main_frame)
        self.song_list_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def _create_control_widgets(self):
        """Populates the bottom controls frame."""
        # Center the controls
        self.controls_frame.grid_columnconfigure(0, weight=1)
        self.controls_frame.grid_columnconfigure(1, weight=1)
        self.controls_frame.grid_columnconfigure(2, weight=1)
        self.controls_frame.grid_rowconfigure(0, weight=1)
        self.controls_frame.grid_rowconfigure(1, weight=1)

        # Button container
        button_bar = ctk.CTkFrame(self.controls_frame)
        button_bar.grid(row=0, column=0, columnspan=3, pady=10)

        # All buttons call a METHOD (a function in a class)
        self.prev_btn = ctk.CTkButton(button_bar, text="Prev", command=self.prev_song, width=70)
        self.prev_btn.pack(side="left", padx=10)
        
        self.play_btn = ctk.CTkButton(button_bar, text="Play", command=self.pause_toggle, width=100, font=ctk.CTkFont(weight="bold"))
        self.play_btn.pack(side="left", padx=10)
        
        self.next_btn = ctk.CTkButton(button_bar, text="Next", command=self.next_song, width=70)
        self.next_btn.pack(side="left", padx=10)
        
        # Now Playing label
        self.now_playing_label = ctk.CTkLabel(self.controls_frame, text="Now Playing: ---", font=ctk.CTkFont(size=12))
        self.now_playing_label.grid(row=1, column=0, columnspan=3)

    # --- Core Logic FUNCTIONS ---

    def populate_library_from_data(self):
        """
        Loads the entire library.
        In a real app, this would call:
        self.library = load_full_library() 
        
        For this example, we use DUMMY DATA.
        *** REPLACE 'music/...' WITH YOUR ACTUAL .MP3 FILE PATHS ***
        """
        
        # Dummy Data: Create Album OBJECTS, which contain Song OBJECTS
        album1 = Album("The Dark Side of the Moon", "Pink Floyd", 1973)
        album1.add_song(Song("Speak to Me", "Pink Floyd", "TDSotM", "music/song1.mp3"))
        album1.add_song(Song("Breathe (In the Air)", "Pink Floyd", "TDSotM", "music/song2.mp3"))
        album1.add_song(Song("Time", "Pink Floyd", "TDSotM", "music/song3.mp3"))

        album2 = Album("Abbey Road", "The Beatles", 1969)
        album2.add_song(Song("Come Together", "The Beatles", "Abbey Road", "music/song4.mp3"))
        album2.add_song(Song("Something", "The Beatles", "Abbey Road", "music/song5.mp3"))

        album3 = Album("Nevermind", "Nirvana", 1991)
        album3.add_song(Song("Smells Like Teen Spirit", "Nirvana", "Nevermind", "music/song6.mp3"))

        # Add the new OBJECTS to our main LIST
        self.library = [album1, album2, album3]
        
        # Now, use a FOR LOOP to display them in the UI
        for album in self.library:
            btn = ctk.CTkButton(
                self.album_list_frame, 
                text=album.get_info(),
                # Use lambda to pass the specific 'album' object to the function
                command=lambda a=album: self.display_songs_for_album(a),
                anchor="w" # Left-align text
            )
            btn.pack(fill="x", pady=4, padx=5)

    def display_songs_for_album(self, album: Album):
        """Called when an album button is clicked."""
        self.current_album = album
        self.current_song_list = album.songs # Get the LIST of songs from the album
        
        # Update the main frame's title
        self.current_album_label.configure(text=f"{album.title} ({album.year})")
        
        # Clear any old songs from the list frame
        for widget in self.song_list_frame.winfo_children():
            widget.destroy()
            
        # LOOP through the new song list and add buttons
        for i, song in enumerate(self.current_song_list):
            song_text = f"{i + 1}. {song.title}"
            btn = ctk.CTkButton(
                self.song_list_frame,
                text=song_text,
                command=lambda s=song: self.play_music(s),
                anchor="w" # Left-align text
            )
            btn.pack(fill="x", pady=3, padx=5)

    def play_music(self, song: Song):
        """Loads and plays the selected song OBJECT."""
        self.current_song = song
        self.now_playing_label.configure(text=f"Now Playing: {song.title} - {song.artist}")
        
        # This is our FILE I/O and EXCEPTION HANDLING block
        try:
            pygame.mixer.music.load(song.filepath)
            pygame.mixer.music.play(loops=0)
            self.__is_playing = True
            self.play_btn.configure(text="Pause")
            
        except pygame.error as e:
            # Handle file not found, codec errors, etc.
            messagebox.showerror("Playback Error", f"Could not play '{song.title}':\n{e}")
            self.current_song = None
            self.__is_playing = False
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")
            self.__is_playing = False

    def pause_toggle(self):
        """Pauses or unpauses the currently playing music."""
        # Guard clause: Do nothing if no song is loaded
        if not self.current_song:
            return

        if self.__is_playing:
            pygame.mixer.music.pause()
            self.__is_playing = False
            self.play_btn.configure(text="Play")
        else:
            pygame.mixer.music.unpause()
            self.__is_playing = True
            self.play_btn.configure(text="Pause")
            
    def next_song(self):
        """Plays the next song in the current_song_list."""
        if not self.current_song or not self.current_song_list:
            return
            
        try:
            # Find the index of the current song in the LIST
            current_index = self.current_song_list.index(self.current_song)
            
            # Use modulo operator to LOOP back to the start
            next_index = (current_index + 1) % len(self.current_song_list)
            
            next_s = self.current_song_list[next_index]
            self.play_music(next_s)
            
        except ValueError:
            # If song isn't in list, just play the first song
            if self.current_song_list:
                self.play_music(self.current_song_list[0])

    def prev_song(self):
        """Plays the previous song in the current_song_list."""
        if not self.current_song or not self.current_song_list:
            return

        try:
            current_index = self.current_song_list.index(self.current_song)
            
            # Modulo operator handles negative index wrap-around perfectly
            prev_index = (current_index - 1) % len(self.current_song_list)
            
            prev_s = self.current_song_list[prev_index]
            self.play_music(prev_s)
            
        except ValueError:
            if self.current_song_list:
                self.play_music(self.current_song_list[0])
