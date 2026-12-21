from PIL import Image
import tkinter as tk
import pygame

def music_player():
    pygame.init()
    pygame.mixer.music.load("Jingle-Bells.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
music_player()


im = Image.open("funny.jpg")
im.show()