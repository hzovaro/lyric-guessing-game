from dataclasses import dataclass
import string

import numpy as np
import tkinter as tk
from tkinter import ttk 


NCOLS = 8

foabp_lyrics = [
    "Sunlight coming through the haze", 
    "No gaps in the blind, to let it inside", 
    "The bed is unmade, some music still plays", 
    "TV, yeah, it's always on", 
    "A flicker on the screen, a movie actress screams", 
    "I'm basking in the shit, flowing out of it", 
    "I'm stoned in the mall again", 
    "Terminally bored, shuffling round the stores", 
    "And shoplifting is getting so last year's thing", 
    "Xbox is a god to me", 
    "A finger on the switch, my mother is a bitch", 
    "My father gave up ever trying to talk to me", 
    "Don't try engaging me", 
    "The vaguest of shrugs, the prescription drugs", 
    "You'll never find, a person inside", 
    "My face is mogadon", 
    "Curiosity, has given up on me", 
    "I'm tuning out desires, the pills are on the rise", 
    "How can I be sure I'm here?", 
    "The pills that I've been taking confuse me", 
    "I need to know that someone sees that", 
    "There's nothing left, I simply am not here", 
    "I'm through with pornography", 
    "The action is tame, the acting is lame", 
    "Explicitly dull, arousal annulled", 
    "Your mouth should be boarded up", 
    "Talking all day, with nothing to say", 
    "Your shallow proclamations, all misinformation", 
    "My friend says he wants to die", 
    "He's in a band, they sound like Pearl Jam", 
    "The clothes are all black, the music is crap", 
    "In school I don't concentrate", 
    "And sex is kinda fun but just another one", 
    "Of all the empty ways of using up a day", 
    "How can I be sure I'm here?", 
    "The pills that I've been taking confuse me", 
    "I need to know that someone sees that", 
    "There's nothing left, I simply am not here", 
    "Bipolar disorder", 
    "Can't deal with the boredom", 
    "Bipolar disorder", 
    "Can't deal with the boredom", 
    "You don't try to be liked", 
    "You don't mind", 
    "You feel no sun", 
    "You steal a gun", 
    "To kill time", 
    "You're somewhere, you're nowhere", 
    "You don't care", 
    "You catch the breeze", 
    "You still the leaves", 
    "So now where?", 
]


def process_lyrics(raw_lyrics: list[str]) -> list[str]:
    """Process lyrics"""
    return [word for line in raw_lyrics for word in line.split()]


def get_lyrics(song_title: str) -> list[str]:
    """Get song lyrics from title."""
    if song_title == "Fear of a Blank Planet":
        return process_lyrics(foabp_lyrics)


# Initialise lyrics 
lyrics = get_lyrics("Fear of a Blank Planet")
lyrics_left = lyrics.copy()
lyrics_guessed = []

# Figure out how many rows we need 
nrows = len(lyrics) // NCOLS + int(np.mod(len(lyrics), NCOLS) > 0)

@dataclass
class Lyric:
    lyric_lower: str
    lyric_original: str
    label: ttk.Label


class LyricGuessingGame():

    def __init__(self, root: tk.Tk):
        
        # Create the main frame 
        mainframe = ttk.Frame(root)
        mainframe.grid(row=0, column=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        # Guess label
        guess_label = ttk.Label(mainframe, text="Enter your guess:").grid(row=0, 
                                                                        column=NCOLS // 2)

        # Create text entry field 
        self.guess_var = tk.StringVar()
        self.guess_var.trace_add("write", self.process_guess)
        self.entry = ttk.Entry(mainframe, width=10, textvariable=self.guess_var)
        self.entry.grid(column=NCOLS // 2, row=1)

        # Create labels for all lyrics
        self.label_dict = {}
        for ll, lyric in enumerate(lyrics):
            col = ll //  nrows
            row = ll % nrows 
            lyric_label = ttk.Label(mainframe)
            lyric_label.grid(column=col, row=row + 2,)
            lyric_label.pack_forget()

            lyric_lower = lyric.lower().strip(string.punctuation)
            if lyric_lower not in self.label_dict:
                self.label_dict[lyric_lower] = [
                    Lyric(
                        lyric_lower=lyric_lower,
                        lyric_original=lyric,
                        label=lyric_label
                    )
                ]
            else:
                self.label_dict[lyric_lower].append(
                    Lyric(
                        lyric_lower=lyric_lower,
                        lyric_original=lyric,
                        label=lyric_label
                    )
                )

        # Start main loop
        self.entry.focus()


    def process_guess(self, *args):
        guess = self.guess_var.get().lower().strip(string.punctuation)
        print(guess)
        if guess in self.label_dict.keys():
            print("You guessed right!")
            # Clear the entry field 
            self.entry.delete(0, "end")

            # Make it appear in the grid 
            for lyric_instance in self.label_dict[guess]:
                lyric_instance.label.config(
                    text=lyric_instance.lyric_original,
                ) 
            # Remove from dictionary 
            del self.label_dict[guess]


if __name__ == "__main__":
    root = tk.Tk()
    LyricGuessingGame(root)
    root.mainloop()