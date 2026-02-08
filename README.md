# Note-guessr

A tiny Python script that shows an image of a musical note and asks you to guess its name (e.g. C4, A5).

## Requirements

- Python 3.8+
- Pillow (PIL)

Install dependencies:

```bash
pip install pillow
```

## Usage

From the project root run:

```bash
python "#note-guessr.py"
```

- When prompted type `r`, `ready`, `y`, or `yes` to start.
- Guess the shown note using the letter + octave format (e.g. `C4` for middle C, `B3` for one down, and `D4` for one up).
- The script will tell you whether your guess was correct and show the correct note if not.

To stop the program, press `Ctrl+C` in the terminal.

## Notes / Configuration

- The `notes` dictionary in `#note-guessr.py` maps note names to PNG files in the `Notes/` folder. Example: `"C4": "Notes/C4.png"`.
- To add or change notes, update the `notes` dict and place the corresponding PNG files into the `Notes/` folder.
- On some systems `Image.show()` uses the default image viewer; ensure you have one configured.

## Troubleshooting

- If the images fail to open, verify the paths in the `notes` dict and that PNG files exist in `Notes/`.
- If `python "#note-guessr.py"` fails because of the `#` in the filename, rename the script (e.g. `note_guessr.py`) and update any references.

