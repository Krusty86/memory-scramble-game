import pygame
#screen dimensions
WIDTH, HEIGHT= 1000, 700
txtFont = pygame.font.Font('fonts/Lexend-ExtraBold.ttf', 30)

# Colors     R    G    B
GRAY     = (100, 100, 100)
NAVYBLUE = ( 60,  60, 100)
WHITE    = (255, 255, 255, 120)
RED      = (255,   0,   0)
GREEN    = (  0, 255,   0)
BLUE     = (  0,   0, 255)
YELLOW   = (255, 255,   0)
ORANGE   = (255, 128,   0)
PURPLE   = (255,   0, 255)
CYAN     = (  0, 255, 255)
# difficulties
DIFFICULTIES = {
    "Easy": {"grid": 4, "levels" : 3, "cardSize": (100, 125)},
    "Normal": {"grid": 5, "levels" : 4, "cardSize": (80, 100)},
    "Hard": {"grid": 6, "levels" : 5, "cardSize": (65, 80)},
}

backBtnInGame = {'Back': pygame.Rect(850, 600, 100, 60)}

def generateMenuButtons(width, height):
    #buttons
    btnWidth, btnHeight = 280, 70
    btnSpacing = 15
    xStart = (width - btnWidth) // 2
    totalHeight = 4 * btnHeight + 3* btnSpacing
    yStart = (height - totalHeight) // 2
    buttons = {
            'Start': pygame.Rect(xStart, yStart, btnWidth, btnHeight),
            'Difficulty': pygame.Rect(xStart, yStart + btnHeight + btnSpacing, btnWidth, btnHeight),
            'Themes': pygame.Rect(xStart, yStart + 2*(btnHeight + btnSpacing), btnWidth//2 + 8, btnHeight),  
            'Icons': pygame.Rect(xStart + btnWidth//2 + 15 , yStart + 2*(btnHeight + btnSpacing), btnWidth//2 - 15, btnHeight),
            'Instructions': pygame.Rect(xStart, yStart + 3*(btnHeight + btnSpacing), btnWidth, btnHeight),
            'Ranking': pygame.Rect(xStart, yStart + 4*(btnHeight + btnSpacing), btnWidth//2 + 8, btnHeight),
            'Exit': pygame.Rect(xStart + btnWidth//2 + 15, yStart + 4*(btnHeight + btnSpacing), btnWidth//2 -15, btnHeight),
        }
    return buttons

def generateDiffButtons(width, height):
    diffBtnWidth, diffBtnHeight = 200, 60   #   Difficulty selection buttons
    btnSpacing = 15
    diffXPos = (width - diffBtnWidth) // 2
    diffTotalHeight = 3 * diffBtnHeight + 2 * btnSpacing
    diffYStart = (height - diffTotalHeight) //  2
    diffButtons = {
        "Easy": pygame.Rect(diffXPos, diffYStart, diffBtnWidth, diffBtnHeight),
        "Normal": pygame.Rect(diffXPos, diffYStart + diffBtnHeight + btnSpacing, diffBtnWidth, diffBtnHeight),
        "Hard": pygame.Rect(diffXPos, diffYStart + 2*(diffBtnHeight + btnSpacing), diffBtnWidth, diffBtnHeight),
        }
    return diffButtons

#sub menu btns
bw, bh = 240, 80
spacing = 20
x = (WIDTH - bw)//2
y = 150
options =['Foods', 'Fruits', 'Vehicles']
iconPositions = [
    # First row (top)
    (100, 200), (250, 220), (400, 190), (550, 210), (700, 200), (850, 220),
    # Second row
    (100, 300), (250, 320), (400, 290), (550, 310), (700, 300), (850, 320),
    # Third row
    (100, 400), (250, 420), (400, 390), (550, 410), (700, 400), (850, 420),
    # Fourth row (bottom)
    (100, 500), (250, 520), (400, 490), (550, 510), (700, 500), (850, 520),

    # Additional scattered positions for variety
    (150, 250), (300, 270), (450, 240), (600, 260), (750, 250), (900, 270),
    (150, 350), (300, 370), (450, 340), (600, 360), (750, 350), (900, 370),
    (150, 450), (300, 470), (450, 440), (600, 460), (750, 450), (900, 470)
]

nextLevel = txtFont.render('Do you want to advance to the next difficulty?', True, YELLOW)

nextLevel_rect = nextLevel.get_rect(center=(WIDTH//2, HEIGHT//2))
yesBtn_rect = pygame.Rect((nextLevel_rect.x, HEIGHT//2 + nextLevel.get_height() + 20 , bw, bh))
noBtn_rect = pygame.Rect((nextLevel_rect.x + nextLevel.get_width() - bw, HEIGHT//2 + nextLevel.get_height() + 20 , bw, bh))


THEMES = {
    "White": {
        "background": (240, 240, 245),
        "cardBack": (220, 220, 230),
        "cardFront": (255, 255, 255),
        "text": (50, 50, 50),
        "accent": (0, 150, 255),
        "hover": (180, 230, 255),
        "timer": (100, 100, 100),
        "button": (250, 250, 250),
        "buttonText": (70, 130, 200)
    },
    "Dark": {
        "background": (30, 30, 35),
        "cardBack": (60, 60, 70),
        "cardFront": (80, 80, 90),
        "text": (220, 220, 220),
        "accent": (0, 200, 150),
        "hover": (0, 180, 130),
        "timer": (170, 170, 170),
        "button": (50, 50, 60),
        "buttonText": (0, 200, 150)
    },
    "Crimson": {
        "background": (25, 20, 20),
        "cardBack": (120, 30, 50),
        "cardFront": (180, 50, 70),
        "text": (255, 240, 230),
        "accent": (255, 180, 0),
        "hover": (255, 200, 50),
        "timer": (255, 220, 180),
        "button": (150, 40, 60),
        "buttonText": (255, 200, 100)
    },
    "Ocean": {
        "background": (10, 30, 50),
        "cardBack": (20, 80, 120),
        "cardFront": (40, 140, 180),
        "text": (230, 245, 255),
        "accent": (0, 255, 200),
        "hover": (100, 220, 255),
        "timer": (180, 220, 240),
        "button": (30, 100, 150),
        "buttonText": (200, 250, 255)
    }
}

# instructions
instructions = [
            'HOW TO PLAY?',
            '1. Memorize the cards shown at the start',
            '2. Find the card matching the target',
            '3. You have 10 seconds to select a card',
            '4. Match the target card to advance levels',
            '5. Complete all levels to win!',
            '',
            'MODES/DIFFICULTIES',
            'Easy: 4x4 Grid, 3 levels',
            'Normal: 5x5 Grid, 4 levels',
            'Hard: 6x6 Grid, 5 levels'   
        ]