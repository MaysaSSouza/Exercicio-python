'''Para fazer tocar musica em mp3, precisa colar a musica aqui'''
import pygame
pygame.init()
pygame.mixer.music.load('nomedamusica')
pygame.mixer.music.play()
pygame.event.wait()