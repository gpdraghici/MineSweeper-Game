import pygame
import os

TITLE = "Minesweeper Clone"
AMOUNT_MINES = 50
TILESIZE = 40
ROWS = 15
COLS = 15
WIDTH = TILESIZE * ROWS
HEIGHT = TILESIZE * COLS
FPS = 60


tile_numbers = []
for i in range(1, 9):
    tile_numbers.append(pygame.transform.scale(pygame.image.load(os.path.join("tiles", f"{i}.png")), (TILESIZE, TILESIZE)))

tile_empty = pygame.transform.scale(pygame.image.load(os.path.join("tiles", "Empty.png")), (TILESIZE, TILESIZE))
tile_exploded = pygame.transform.scale(pygame.image.load(os.path.join("tiles", "Exploded.png")), (TILESIZE, TILESIZE))
tile_flag = pygame.transform.scale(pygame.image.load(os.path.join("tiles", "Flag.png")), (TILESIZE, TILESIZE))
tile_mine = pygame.transform.scale(pygame.image.load(os.path.join("tiles", "Mine.png")), (TILESIZE, TILESIZE))
tile_unknown = pygame.transform.scale(pygame.image.load(os.path.join("tiles", "Unknown.png")), (TILESIZE, TILESIZE))
tile_not_mine = pygame.transform.scale(pygame.image.load(os.path.join("tiles", "NotMine.png")), (TILESIZE, TILESIZE))
