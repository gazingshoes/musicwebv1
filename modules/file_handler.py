import json # nyimpen dictionaries jadi string pake JSON
from .media import Song # import class song ke file ini

SAVE_PATH = "data/playlists/"

def save_playlist(playlist_name: str, song_list: list):
    """
    A function that takes a name and a LIST of Song objects[cite: 15, 745].
    It saves them to a file.
    """
    # Convert our list of Song objects into a list of DICTIONARIES 
    playlist_data = [song.to_dictionary() for song in song_list]
    
    filepath = f"{SAVE_PATH}{playlist_name}.json" # Using string formatting

    # Here is our Exception Handling! 
    try:
        with open(filepath, "w") as f:
            json.dump(playlist_data, f, indent=4)
        print(f"Playlist '{playlist_name}' saved!")
        
    except IOError:
        print(f"Error: Could not write to file at {filepath}")
    except Exception as e:
        # A general 'except' for other problems [cite: 552, 594]
        print(f"An unexpected error occurred: {e}")

def load_playlist(playlist_name: str) -> list:
    """
    A function that loads a playlist file and returns a LIST of Song objects.
    """
    filepath = f"{SAVE_PATH}{playlist_name}.json"
    
    try:
        with open(filepath, "r") as f:
            playlist_data = json.load(f) # Read the file
            
            song_list = []
            
            # We must LOOP [cite: 149] through the data we loaded
            for song_dict in playlist_data:
                # Create a new Song OBJECT [cite: 603] from the DICTIONARY [cite: 396]
                song = Song(
                    title=song_dict.get("title"),
                    artist=song_dict.get("artist"),
                    album=song_dict.get("album"),
                    filepath=song_dict.get("filepath")
                )
                song_list.append(song) # Add the new object to our LIST [cite: 188]
            
            return song_list

    except FileNotFoundError:
        print(f"Error: Playlist file '{filepath}' not found.")
        return [] # Return an empty list
    except json.JSONDecodeError:
        print(f"Error: Could not read playlist file. Is it corrupted?")
        return []
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return []