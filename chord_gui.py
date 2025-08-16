import random
import tkinter as tk

keys = {
    "C": ["C", "Dm", "Em", "F", "G", "Am"],
    "G": ["G", "Am", "Bm", "C", "D", "Em"],
    "D": ["D", "Em", "F#m", "G", "A", "Bm"],
    "A": ["A", "Bm", "C#m", "D", "E", "F#m"],
    "E": ["E", "F#m", "G#m", "A", "B", "C#m"],
    "B": ["B", "C#m", "D#m", "E", "F#", "G#m"],
    "F": ["F", "Gm", "Am", "Bb", "C", "Dm"],
    "Bb": ["Bb", "Cm", "Dm", "Eb", "F", "Gm"],
    "Eb": ["Eb", "Fm", "Gm", "Ab", "Bb", "Cm"],
    "Ab": ["Ab", "Bbm", "Cm", "Db", "Eb", "Fm"],
    "Db": ["Db", "Ebm", "Fm", "Gb", "Ab", "Bbm"],
    "Gb": ["Gb", "Abm", "Bbm", "Cb", "Db", "Eb"],
    "Cb": ["Cb", "Dbm", "Ebm", "Fb", "Gb", "Abm"]
}

progressions = {
    "I-IV-V-I": [0, 3, 4, 0],
    "I-vi-IV-V": [0, 5, 3, 4],
    "ii-V-I": [1, 4, 0],
    "I-ii-V-I": [0, 1, 4, 0],
    "I-IV-vi-V": [0, 3, 5, 4],
    "I-V-vi-IV": [0, 4, 5, 3],
}

def generate_random_progression(length=4):
    degrees = ["I", "ii", "iii", "IV", "V", "vi"]
    progression = ["I"]  # Start with I

    for i in range(1, length - 1):
        # Avoid repeating the same degree
        choices = [d for d in degrees if d != progression[-1]]
        progression.append(random.choice(choices))

    # End with V or I for resolution
    progression.append(random.choice(["V", "I"]))
    return "-".join(progression)

def generate_progression():
    keys_list = list(keys.keys())
    key = random.choice(keys_list)
    chords = keys[key]
    progression_degrees = generate_random_progression(length=4).split("-")
    chord_map = {"I": 0, "ii": 1, "iii": 2, "IV": 3, "V": 4, "vi": 5}
    jazzy_chords = []
    for degree in progression_degrees:
        idx = chord_map[degree]
        chord = chords[idx]
        if degree in ["I", "IV"]:
            chord += "maj7"
        jazzy_chords.append(chord)
    result.set(f"Key: {key}\nProgression: {'-'.join(progression_degrees)}\n{' > '.join(jazzy_chords)}")
    
# GUI setup
root = tk.Tk()                             # Make the main window
root.title("Random Chord Progression Generator")  # Set the window title
root.geometry("400x200")                   # Set the window size
result = tk.StringVar()                    # This holds the text for the label
result.set("Click the button to generate a progression!")  # Set the starting text
label = tk.Label(root, textvariable=result, font=("Arial", 12), justify="left")  # Make the label
label.pack(pady=20)                        # Put the label in the window
button = tk.Button(root, text="Generate Progression", command=generate_progression, font=("Arial", 12))  # Make the button
button.pack(pady=10)                       # Put the button in the window

root.mainloop()                          # Start the GUI event loop

