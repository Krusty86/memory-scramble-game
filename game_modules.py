import pygame
from game_settings import WIDTH, HEIGHT
pygame.init()
# modules to handle game data

# screen = pygame.display.set_mode((WIDTH, HEIGHT))

def sortedLst(lst1, lst2, lst3):
    lst1.sort(reverse=True)
    lst2.sort(reverse=True)
    lst3.sort(reverse=True)
    return lst1, lst2, lst3

def selectHighScore(file):
    file = open(file,'r')
    lst = file.readlines()
    easy, normal, hard = [], [], []
    if lst:
        for line in lst:
            if 'Easy' in line:  easy.append(line[len(line)-2])
            elif 'Normal' in line:  normal.append(line[len(line)-2])
            else:   hard.append(line[len(line)-2])
    else:
        return 0, 0
    file.close()
    if hard:    return max(hard), 'Hard'
    elif normal:    return max(normal), 'Normal'
    else:   return max(easy), 'Easy'

def filteredGameHistory(file):
    with open(file,'r') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    
    diffOrder = {'Hard': 0, 'Normal': 1, 'Easy': 2} #defining sorting order
    # count occurences and filter duplicates
    countDict = {}
    filteredHistory = []
    
    for line in lines:
        if line not in countDict:
            countDict[line] = 0
        
        if countDict[line] < 2:
            filteredHistory.append(line)
            countDict[line] += 1
    
    def sortKey(item):
        '''Custom sorting function'''
        parts = item.split()
        difficulty = parts[0]
        level = int(parts[1])
        
        if difficulty == 'Hard':
            levelScore = 5 - level
        else:
            levelScore = 3 - level
        return (diffOrder[difficulty], levelScore)

    sortedHistory = sorted(filteredHistory, key=sortKey)
    # print(sortedHistory)
    return sortedHistory
         
def showRanking(screen=None, colors=[]):
    '''
        func to show rankings
    '''
    surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    #installing fonts
    titleFont = pygame.font.Font('fonts\Lexend-Bold.ttf', 40)
    headerFont = pygame.font.Font('fonts\Lexend-Bold.ttf', 26)
    emptyFont = pygame.font.Font('fonts\Lexend-Bold.ttf', 22)
    fonts = pygame.font.get_fonts()
    emoji_font = None
    for font in fonts:
        if 'emoji' in font.lower():
            emoji_font = font
            break
    if emoji_font:
        normalFont = pygame.font.SysFont(emoji_font, 20)
    else:        
        normalFont = pygame.font.Font('fonts\Lexend-Regular.ttf', 20)
    btn = pygame.mixer.Sound('audio/button.wav')

    running = True
    # leaderboard panel
    panel_width = 400
    panel_height = 450
    panel_x = (WIDTH - panel_width)//2
    panel_y = (HEIGHT - panel_height) // 2
    panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
    
    #texts
    title = titleFont.render('Leaderboard', True, colors['text'])
    title_rect = title.get_rect(center=(panel_rect.x+200, panel_rect.y+30))
    dividerLine = pygame.Rect((title_rect.x -30 , title_rect.y + 50, title.get_width() + 60 , 2))
    rank = headerFont.render('Rank', True, colors['text'])
    rank_rect = pygame.Rect((dividerLine.x - 9, dividerLine.y + 5, rank.get_width(), rank.get_height()))
    difficulty = headerFont.render('Difficulty', True, colors['text'])
    difficulty_rect = pygame.Rect((rank_rect.x + rank.get_width() + 40, dividerLine.y + 5, difficulty.get_width(), difficulty.get_height()))
    level = headerFont.render('Level', True, colors['text'])
    level_rect  = pygame.Rect((difficulty_rect.x + difficulty.get_width() + 40, dividerLine.y + 5, level.get_width(), level.get_height()))
    
    # close button
    closeBtn = titleFont.render(f'Back', True, colors['buttonText'])
    closeBtnTxt_rect = closeBtn.get_rect(center=(WIDTH//2, panel_rect.y + panel_height + 35))
    closeBtn_rect = pygame.Rect((closeBtnTxt_rect.x-10, closeBtnTxt_rect.y, closeBtn.get_width()+20, closeBtn.get_height()))
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:   pygame.quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if closeBtnTxt_rect.collidepoint(event.pos): 
                    btn.play()
                    running = False
        surf.fill((*colors['background'],5))
        pygame.draw.rect(screen, colors['cardBack'],(0,0,WIDTH, HEIGHT), 3)
        pygame.draw.rect(surf,(*colors['cardBack'], 50), panel_rect, border_radius=20)
        surf.blit(title, title_rect)
        pygame.draw.rect(surf, colors['accent'], dividerLine , border_radius=10)
        #blit texts
        surf.blit(rank, rank_rect)
        surf.blit(difficulty, difficulty_rect)
        surf.blit(level, level_rect)
        
        #rankings
        history = filteredGameHistory('history.txt')
        if history:
            for i, line in enumerate(history):
                rankNum = normalFont.render(f'{i+1}', True, colors['text'])
                rankNum_rect = rankNum.get_rect(center=(rank_rect.centerx, rank_rect.y + 45 + i*25))
                diffTxt = normalFont.render(line[:len(line)-2], True, colors['text'])
                diffRect = diffTxt.get_rect(center=(difficulty_rect.centerx, difficulty_rect.y + 45 + i*25))
                levelTxt = normalFont.render(line[len(line)-1], True, colors['text'])
                levelTxt_rect = levelTxt.get_rect(center=(level_rect.centerx, level_rect.y + 45 + i*25))
                divider = normalFont.render('-'*42, True, colors['hover'])
                surf.blit(rankNum, rankNum_rect)
                if i < 3:
                    crown = normalFont.render(' 👑', True, colors['text'])
                    crown_rect = crown.get_rect(center=(diffTxt.get_width() + diffRect.x + 10, difficulty_rect.y + 45 + i*25))
                    surf.blit(diffTxt, diffRect)
                    surf.blit(crown, crown_rect)
                else:
                    surf.blit(diffTxt, diffRect)
                surf.blit(levelTxt, levelTxt_rect)
                surf.blit(divider, (rank_rect.x, rankNum_rect.y + 11 ))
                if i == 12: break
        else:
            empty = emptyFont.render('No Game History Exists ATM', True, colors['text'])
            empty_rect = empty.get_rect(center=(panel_rect.centerx, panel_rect.y + panel_height//2))
            surf.blit(empty, empty_rect)
        
        pygame.draw.rect(screen, colors['button'], closeBtn_rect , border_radius=9)
        screen.blit(closeBtn, closeBtnTxt_rect)
        screen.blit(surf, (0,0))
        pygame.display.update() 

def loadImages():
    '''Loading Images'''
    def loadAndScale(imagePath, scale=1.3):
        '''    function for to load image and scaling  '''
        img = pygame.image.load(imagePath).convert_alpha()
        return pygame.transform.rotozoom(img,0,scale)

    playBtn = loadAndScale('graphics/volumes/audio-waves.png')
    muteBtn = loadAndScale('graphics/volumes/audio-waves (1).png')
    volumeBtns = [playBtn, muteBtn]
    
    # fruits
    avocado = loadAndScale('graphics/fruits/avocado.png')
    lemon = loadAndScale('graphics/fruits/lemon.png')
    strawberry = loadAndScale('graphics/fruits/strawberry.png')
    tangerine = loadAndScale('graphics/fruits/tangerine.png')
    tomato = loadAndScale('graphics/fruits/tomato.png')
    waterMelon = loadAndScale('graphics/fruits/watermelon.png')
    carrot = loadAndScale('graphics/fruits/carrot.png')
    mango = loadAndScale('graphics/fruits/mango.png')
    mushroom = loadAndScale('graphics/fruits/mushroom.png')
    pineapple = loadAndScale('graphics/fruits/pineapple.png')
    apple = loadAndScale('graphics/fruits/apple.png')
    coconut = loadAndScale('graphics/fruits/coconut.png')
    fruits = [avocado, apple, coconut, lemon, carrot, strawberry, mushroom, mango, pineapple, tangerine, tomato, waterMelon]
    fruitNames = ["Avocado", 'Apple', 'Coconut', "Lemon", "Strawberry", "Tangerine", "Tomato", "Watermelon",'Carrot', 'Mushroom', 'Mango', 'Pineapple']
    
    #foods
    curry = loadAndScale('graphics/foods/curry.png')
    fries = loadAndScale('graphics/foods/fries.png')
    hamburger = loadAndScale('graphics/foods/hamburger.png')
    pancakes = loadAndScale('graphics/foods/pancakes.png')
    pizza = loadAndScale('graphics/foods/pizza.png')
    popcorn = loadAndScale('graphics/foods/popcorn.png')
    riceBall = loadAndScale('graphics/foods/riceBall.png')
    riceCracker = loadAndScale('graphics/foods/riceCracker.png')
    salad = loadAndScale('graphics/foods/salad.png')
    sandwich = loadAndScale('graphics/foods/sandwich.png')
    bento = loadAndScale('graphics/foods/bento.png')
    ramen = loadAndScale('graphics/foods/ramen.png')
    foods = [curry, fries, hamburger, pancakes, pizza, popcorn, riceBall, riceCracker, salad, sandwich, bento, ramen]
    foodNames = ['Curry', 'Fries', 'Hamburger','Pancakes', 'Pizza', 'Popcorn', 'RiceBall', 'riceCracker', 'Salad', 'Sandwich', 'Ramen', 'Bento']
    
    #vehicels
    airplane = loadAndScale('graphics/vehicles/airplane.png')
    ambulance = loadAndScale('graphics/vehicles/ambulance.png')
    bus = loadAndScale('graphics/vehicles/bus.png')
    fireEngine = loadAndScale('graphics/vehicles/fireEngine.png')
    miniBus = loadAndScale('graphics/vehicles/miniBus.png')
    motorboat = loadAndScale('graphics/vehicles/motorboat.png')
    scooter = loadAndScale('graphics/vehicles/scooter.png')
    steamLocomotive = loadAndScale('graphics/vehicles/steamLocomotive.png')
    taxi = loadAndScale('graphics/vehicles/taxi.png')
    truck = loadAndScale('graphics/vehicles/truck.png')
    bike = loadAndScale('graphics/vehicles/bike.png')
    raceCar = loadAndScale('graphics/vehicles/raceCar.png')
    vehicles = [airplane, ambulance, bus, fireEngine, miniBus, motorboat, scooter, steamLocomotive, taxi, truck, bike, raceCar]
    vehicleNames = ['Airplane', 'Ambulance', 'Bus', 'FireEngine', 'MiniBus', 'Motorboat', 'Scooter', 'SteamLocomotive', 'Taxi', 'Truck', 'Bike', 'RaceCar']
    
    return volumeBtns, fruits, fruitNames, foods, foodNames, vehicles, vehicleNames