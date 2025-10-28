# We're defining the 'template' for our media objects

class Media(object):
    """
    A base class for any media. Uses 'object' as the parent.
    """
    def __init__(self, title, duration):
        self.title = title       # A public attribute
        self.duration = duration

    def get_info(self):
        return f"{self.title} - {self.duration}s"

class Song(Media):
    """
    The Song class 'is-a' Media object. This is INHERITANCE.
    It inherits 'title' and 'duration' from the Media class.
    """
    def __init__(self, title, artist, album, filepath, duration=0):
        # Use super() to call the parent's __init__ method
        super().__init__(title, duration) 
        
        # Attributes specific to Song
        self.artist = artist
        self.album = album
        self.filepath = filepath # A string data type

    def get_info(self):
        # This is Polymorphism! We're overriding the parent's method.
        return f"{self.title} by {self.artist} ({self.album})"

    def to_dictionary(self):
        # A helper method to convert our object to a DICTIONARY
        # This will be super useful for saving to a file.
        return {
            "title": self.title,
            "artist": self.artist,
            "album": self.album,
            "filepath": self.filepath,
            "duration": self.duration
        }

class Album:
    """
    This is the new class to hold our albums.
    It follows the same OOP principles.
    """
    def __init__(self, title, artist, year, cover_art_path=None):
        self.title = title
        self.artist = artist
        self.year = year
        self.cover_art_path = cover_art_path
        self.songs = []  # A LIST of Song objects!

    def add_song(self, song: Song):
        """A method to add a Song object to this album's list."""
        self.songs.append(song)

    def get_info(self):
        return f"{self.title} - {self.artist} ({self.year})"
