import pygame
from game_settings import YELLOW, WIDTH, HEIGHT
pygame.init()
txtFont = pygame.font.Font('fonts/Lexend-ExtraBold.ttf', 30)
winMsg = txtFont.render("Congratulations! You've passed every level.",True, YELLOW)
winMsg_rect = winMsg.get_rect(center=(WIDTH//2, HEIGHT//2))
nextLvlMsg_1 = txtFont.render("Correct Card Selected!", True, YELLOW)
nextLvlMsg_2 = txtFont.render("Proceeding to the next level...", True, YELLOW)
nextLevelMsg = [nextLvlMsg_1, nextLvlMsg_2]
rect_1 = nextLvlMsg_1.get_rect(center=(WIDTH//2, HEIGHT//2))
rect_2 = nextLvlMsg_2.get_rect(center=(WIDTH//2, HEIGHT//2 +50))
nextLevelMsg_rect = [rect_1, rect_2]
loseMsg = txtFont.render("Better Luck Next Time!", True, YELLOW)
loseMsg_rect = loseMsg.get_rect(center=(WIDTH//2, HEIGHT//2))
nextLevel = txtFont.render('Do you want to advance to the next difficulty?', True, YELLOW)


pygame.quit()