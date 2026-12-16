from PIL import Image
import tkinter as tk
import pygame

def music_player():
    pygame.init()
    pygame.mixer.music.load("Jingle-Bells.mp3")
    pygame.mixer.music.play
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
music_player()

with Image.open("funny.jpg") as img:
    resized = img.resize((300, 300))
