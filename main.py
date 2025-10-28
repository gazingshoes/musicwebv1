import customtkinter as ctk  # import ctk
from modules.app_player import MusicPlayer 

# Set the app's appearance
ctk.set_appearance_mode("dark")  # "dark", "light", or "system"
ctk.set_default_color_theme("blue")

# entry point program
if __name__ == "__main__":
    
    root = ctk.CTk()  # Use ctk.CTk() instead of tk.Tk()
    
    # bikin instance
    app = MusicPlayer(root)
    
    # ... rest of the file is the same ...
    root.mainloop()