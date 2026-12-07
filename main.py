"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = "Name: Echo Orchard\nHook: Every apple you pick replays the sound of the day it grew, so the orchard remembers everything you did.\nCore loop: In the first 30 seconds you shake a tree, catch falling fruit, and hear yesterday's rain in one bite.\nWhy replay: Each run grows a new orchard from your past runs' sounds, so no two harvests — and no two soundtracks — are ever the same."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
