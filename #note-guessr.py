#note-guessr
from PIL import Image
import random
notes = {
    "A5": "Notes\A5.png",
    "B4": "Notes\B4.png",
    "C5": "Notes\C5.png",
    "D5": "Notes\D5.png",
    "E5": "Notes\E5.png",
    "F5": "Notes\F5.png",
    "G5": "Notes\G5.png",
    "A4": "Notes\A4.png",
    "B3": "Notes\B3.png",
    "C4": "Notes\C4.png",
    "C4": "Notes\C4B.png",
    "D4": "Notes\D4.png",
    "E4": "Notes\E4.png",
    "F4": "Notes\F4.png",
    "G4": "Notes\G4.png",
    "A3": "Notes\A3.png",
    "B2": "Notes\B2.png",
    "C3": "Notes\C3.png",
    "D3": "Notes\D3.png",
    "E3": "Notes\E3.png",
    "F3": "Notes\F3.png",
    "G3": "Notes\G3.png",
    "A2": "Notes\A2.png",
    "E2": "Notes\E2.png",
}

def ready_check():
    ready = input('Are you ready? ')
    while ready.lower() not in ('r', 'ready', 'yes', 'y'):
        ready = input('Are you ready? ')

def play():
    ready_check()
    note = random.choice(list(notes.keys()))
    image = Image.open(notes[note])
    image.show()
    guess = input('What note is this? ')
    if guess.upper() == note:
        print('Correct!')
    else:
        print(f'Incorrect! The correct note was {note}.')

print('Welcome to Note-guessr \n A note will be shown and then you guess, if you are incorect the correct note will be shown. The naming system is the letter and then a number corresponding to the octave, lower numbers for lower octaves, higher numbers for higher octaves, C4 is middle C, one lower is B3, and one higher is D4, type r or yes if you are ready')
while True:
    play()