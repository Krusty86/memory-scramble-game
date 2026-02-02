import pygame
import random
from audio import *
from game_modules import *
from game_settings import *
from game_messages import *
# Initialize pygame
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Memory Scramble Game")
icon = pygame.image.load('graphics/apogun.png')
pygame.display.set_icon(icon)

#   installing fonts
try:
    btnFont = pygame.font.Font('fonts\Lexend-SemiBold.ttf', 30)
    txtFont = pygame.font.Font('fonts/Lexend-ExtraBold.ttf', 30)
    labelFont = pygame.font.Font('fonts/Bevan-Regular.ttf', 50)
    titleFont = pygame.font.Font('fonts/Lexend-ExtraBold.ttf',70)
    instructionFont = pygame.font.Font('fonts/Lexend-VariableFont_wght.ttf', 20)
    timerFont = pygame.font.Font('fonts/Lexend-VariableFont_wght.ttf', 22)
    historyTxt = pygame.font.Font('fonts\Sriracha-Regular.ttf', 20)
except:
    btnFont = pygame.font.Font(None, 35)
    txtFont = pygame.font.Font(None, 30)
    labelFont = pygame.font.Font(None, 30)
    titleFont = pygame.font.Font(None, 70)
    instructionFont = pygame.font.Font(None, 20)
    timerFont = pygame.font.Font(None, 22)
    historyTxt = pygame.font.Font(None, 20)

#   Card class
class Cards():
    def __init__(self, symbol, position, size):
        '''
            Initializing cards
        '''
        self.symbol = symbol
        self.position = position
        self.rect = pygame.Rect(position[0], position[1], size[0], size[1])
        self.revealed = False
        self.matched = False
        self.hovered = False
        self.hoverColor = CYAN
        self.hoverThickness = 4

    def draw(self, screen, themeColors):
        # card draw
        if self.revealed or self.matched:
            pygame.draw.rect(screen, themeColors['cardFront'],self.rect,border_radius=5)
            symbolRect = self.symbol.get_rect(center=self.rect.center)
            screen.blit(self.symbol, symbolRect)
        else:
            pygame.draw.rect(screen, themeColors['cardBack'], self.rect, border_radius=5)
            pygame.draw.rect(screen, themeColors['cardBack'], self.rect, width=2,border_radius=5)
        if self.hovered and not self.revealed and not self.matched: pygame.draw.rect(screen, themeColors['hover'], self.rect, self.hoverThickness, border_radius=5) #hover draw

#   Game class
class Game():
    def __init__(self):
        '''
            Initializing Game Variables
        '''
        self.currentTheme = 'Dark'      # default theme
        self.themeColors = THEMES[self.currentTheme]
        self.volumeBtns, self.fruits, self.fruitNames, self.foods, self.foodNames, self.vehicles, self.vehicleNames = loadImages()   #load images
        self.type = { 'Foods': self.foods, 'Fruits': self.fruits, 'Vehicles': self.vehicles}
        self.iconNames = { 'Foods': self.foodNames, 'Fruits': self.fruitNames, 'Vehicles': self.vehicleNames}
        self.currentIconName, self.currentIcon = self.iconNames['Foods'], self.type['Foods']
        self.difficulty = 'Easy'
        self.level = 1
        self.maxLevel = DIFFICULTIES[self.difficulty]['levels']     # max level for specified dfficulty
        self.gameActive = False
        self.showingDifficulty = False
        self.selectedCard = None
        self.countDownActive = False
        self.countDownStart = 0
        self.COUNTDOWNDURATION = 10
        self.next = False
        self.exit = False
        self.cards = []
        self.targetCard, self.targetCardRect = None, None
        self.showTargetCard = False
        self.cardSize = DIFFICULTIES[self.difficulty]["cardSize"]       # get card size depending on the chosen diffculty
        self.margin = 20        # margin between each card        
        self.showWinMsg, self.showLoseMsg, self.showNextLevelMsg = False, False, False        
        self.file = 'history.txt'
        self.musicPlaying = True
        bgOst.play(loops=-1)
        self.volumeBtnRect = pygame.Rect(30, HEIGHT-80, 40, 40) # bottom right position
        self.buttons = generateMenuButtons(WIDTH, HEIGHT)
        self.diffButtons = generateDiffButtons(WIDTH, HEIGHT)
        self.gameFinished = False
        self.isTriggered = False

    def toggleMusic(self):
        '''    Control BGM '''
        self.musicPlaying = not self.musicPlaying
        if self.musicPlaying:   bgOst.play(loops=-1)
        else:   bgOst.stop()
        btn.play()

    def showThemeMenu(self):
        '''    Theme Menu Surface  '''
        running = True
        themeBtns = {} 
        for i, themeName in enumerate(THEMES.keys()):   themeBtns[themeName] = pygame.Rect(x, y + i*(bh + spacing), bw, bh) #create theme buttons            
        while running:
            count = 0
            #Draw theme previews
            screen.fill(self.themeColors["background"])
            pygame.draw.rect(screen, self.themeColors['cardBack'],(0,0,WIDTH, HEIGHT), 3)
            title = titleFont.render("Select Theme", True, self.themeColors["text"])
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 50)) 
            for themeName, rect in themeBtns.items():
                if(count==3):
                    count = 0
                colors = THEMES[themeName]  # Draw button with theme colors
                pygame.draw.rect(screen, colors["button"], rect, border_radius=10)
                pygame.draw.rect(screen, colors["accent"], rect, 2, border_radius=10)
                preview_rect = pygame.Rect(rect.left + 10, rect.top + 10, 60, 60)   # Draw mini preview
                pygame.draw.rect(screen, colors["cardBack"], preview_rect)
                pygame.draw.rect(screen, colors["accent"], preview_rect, 2)
                nameText = btnFont.render(themeName, True, colors["buttonText"])    # Theme name
                if(count==2):
                    screen.blit(nameText, (rect.centerx - nameText.get_width()//2+20, rect.centery - nameText.get_height()//2))
                else:
                    screen.blit(nameText, (rect.centerx - nameText.get_width()//2, rect.centery - nameText.get_height()//2))
                count+=1
                
            backBtn = pygame.Rect(50, HEIGHT-100, 100, 50)  #back button
            self.drawButtons("Back", backBtn)           
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:   pygame.quit() 
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if backBtn.collidepoint(event.pos): 
                        btn.play()
                        running = False                    
                    for themeName, rect in themeBtns.items():
                        if rect.collidepoint(event.pos):
                            btn.play()
                            self.current_theme, self.themeColors = themeName, THEMES[themeName] # Immediate preview update

    def showOptionMenu(self):
        '''    Icon selection surface  '''
        running = True
        optionBtns = {}
        currentBgIcons = self.foods #current background icon
        backgroundIcons = self.createBackgroundIcons(currentBgIcons, iconPositions)
        while running:
            screen.fill(self.themeColors["background"])
            pygame.draw.rect(screen, self.themeColors['cardBack'],(0,0,WIDTH, HEIGHT), 3)
            for iconSurf, pos in backgroundIcons:   screen.blit(iconSurf, pos)   #draw semi-transparent background icons
            title = titleFont.render("Choose Icons", True, self.themeColors["text"])
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))
            for i, option in enumerate(options):
                rect = pygame.Rect(x, y + i *(bh + spacing), bw, bh)    #create buttons
                optionBtns[option] = rect
                btnColor = self.themeColors['background'] if currentBgIcons == self.type[option] else self.themeColors ['button']    #highlight current selection
                #draw buttons  
                pygame.draw.rect(screen, btnColor, rect, border_radius=10)
                pygame.draw.rect(screen, self.themeColors["accent"], rect, 2, border_radius=10)
                #add icon preview
                previewIcon = pygame.transform.scale(self.type[option][0], (40,40))
                screen.blit(previewIcon, (rect.left + 15, rect.centery - 20))
                #btn texts
                nameText = btnFont.render(option, True, self.themeColors["buttonText"])
                if (i == 2):
                    screen.blit(nameText, (rect.centerx - (nameText.get_width()//2)+20, rect.centery - nameText.get_height()//2))
                else: 
                    screen.blit(nameText, (rect.centerx - nameText.get_width()//2, rect.centery - nameText.get_height()//2))
            backBtn = pygame.Rect(50, HEIGHT-100, 100, 50)  # Back button
            self.drawButtons("Back", backBtn)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:   pygame.quit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    btn.play()
                    if backBtn.collidepoint(event.pos): running = False
                    for name, rect in optionBtns.items():
                        if rect.collidepoint(event.pos):
                            currentBgIcons = self.type[name]
                            backgroundIcons = self.createBackgroundIcons(currentBgIcons, iconPositions)
                            print(name, rect)
                            self.currentIcon = self.type[name]
                            self.currentIconName = self.iconNames[name]

    def createBackgroundIcons(self, iconPack, positions):
        ''' helper function to create background icons with transparency 
            returns litst of (surface, position) tuples '''
        iconSize = 50
        bgIcons = []
        for i, pos in enumerate(positions):
            icon = iconPack[i % len(iconPack)]  #cycle through available icons if there are more positions than icons
            scaledIcon = pygame.transform.scale(icon, (iconSize, iconSize)) # scale down the icon
            iconSurf = pygame.Surface((iconSize, iconSize), pygame.SRCALPHA)    #create a transparent surface
            iconSurf.blit(scaledIcon, (0,0))
            alpha = random.randint(80, 120)     #apply transparency 
            iconSurf.fill((255,255,255,alpha), special_flags = pygame.BLEND_RGBA_MULT)
            bgIcons.append((iconSurf, pos))        
        return bgIcons

    def generatePairs(self, lvl):
        '''    generate cards for the match based on the difficulty selected   '''
        symbols = []
        gridSize = DIFFICULTIES[self.difficulty]["grid"]
        totalCards = gridSize * gridSize
        if self.difficulty == 'Hard':   # for hard difficulty with 6x6 grid (36 cards)
            if lvl == 1:    symbols = self.currentIcon[:6] * 6  # 6 pairs of 6 different icons
            elif lvl == 2:  symbols = self.currentIcon[:9] * 4  # 9 pairs of 4 different icons (36 cards)
            elif lvl == 3:  symbols = self.currentIcon[:12] * 3  # 12 pairs of 3 different icons (36 cards)
            elif lvl == 4:  symbols = self.currentIcon[:12] * 3  # 18 pairs (36 cards)
            elif lvl == 5:  symbols = self.currentIcon * 3  #   same 18 pairs (36 cards)
                
        elif self.difficulty == 'Normal': # For Normal difficulty with 5x5 grid (25 cards)
            if lvl == 1:    symbols = self.currentIcon[:5] * 5  # 5 pairs of 5 different icons
            elif lvl == 2:
                symbols = self.currentIcon[:8] * 3 
                symbols += self.currentIcon[:1]  # 8 pairs of 3 + 1 (25 cards)
            elif lvl == 3:
                symbols = self.currentIcon[:10] * 2 
                symbols += self.currentIcon[:5]  # 10 pairs of 2 + 5 (25 cards)
            elif lvl == 4:
                symbols = self.currentIcon[:12]
                symbols += self.currentIcon[:1] # 12 pairs of 2 cards + 1 card
                
        elif self.difficulty == 'Easy': # For Easy difficulty with 4x4 grid (16 cards)
            if lvl == 1:    symbols = self.currentIcon[:4] * 4  # 4 pairs of 4 different icons
            elif lvl == 2:  symbols = self.currentIcon[:8] * 2  # 8 pairs (16 cards)
            elif lvl == 3:
                symbols = self.currentIcon[:12] 
                symbols += self.currentIcon[:4]# 12 unique cards 
        
        random.shuffle(symbols)
        print(f"Generating {len(symbols)} cards for {gridSize}x{gridSize} grid")        ## to test card generated
        return symbols[:totalCards]

    def chooseTarget(self):
        '''choose which card to find''' 
        availabeSymbols = list(set((card.symbol, name) for card, name in zip(self.cards, [self.currentIconName[self.currentIcon.index(f)] for f in [card.symbol for card in self.cards]])))
        target, targetName = random.choice(availabeSymbols)
        targetRect = target.get_rect(center=(WIDTH//2, 100))
        return target, targetRect

    def createCardPositions(self):
        '''
            generate card positions/coordinates
        '''
        gridSize = DIFFICULTIES[self.difficulty]["grid"]
        cardWidth, cardHeight = self.cardSize
        totalWdith = gridSize * cardWidth + (gridSize - 1) * self.margin
        startX = (WIDTH - totalWdith) // 2
        startY = 110
        positions = []
        for row in range(gridSize):
            for col in range(gridSize):
                xPos = startX + col * (cardWidth + self.margin)
                yPos = startY + row * (cardHeight + self.margin)
                positions.append((xPos, yPos))
        print(f"Card positions: {len(positions)}")
        return positions

    def updateDisplay(self, timeLeft = None):
        '''func to update display on the screen'''
        screen.fill(self.themeColors['background'])
        pygame.draw.rect(screen, self.themeColors['cardBack'],(0,0,WIDTH, HEIGHT), 3)
        # print(pygame.mouse.get_pos())
        if self.gameActive:
            # draw card
            for card in self.cards: card.draw(screen,self.themeColors)   
            
            currentDif = txtFont.render(f'{self.difficulty}', True, self.themeColors['text'])
            currentDifRect = currentDif.get_rect(topleft = (50, 80))
            currentDif_1 = txtFont.render(f'Level {self.level}', True, self.themeColors['text'])
            currentDifRect_1 = currentDif_1.get_rect(topleft = (50, 130))
            self.drawButtons('Back',backBtnInGame['Back'])            
            screen.blit(currentDif, currentDifRect)
            screen.blit(currentDif_1, currentDifRect_1)
            
            if self.showTargetCard and hasattr(self, 'targetCard') and hasattr(self, 'targetCardRect'):
                #render the text for the target
                findText = labelFont.render("Find", True, self.themeColors['accent'])
                findTextRect = findText.get_rect(center = (WIDTH//2, 50))
                screen.blit(findText, findTextRect)                
                #draw the target card image next to the text
                targetPos = (findTextRect.right + 10 , findTextRect.centery - self.targetCardRect.height // 2)
                self.targetCardRect.topleft = targetPos
                screen.blit(self.targetCard, self.targetCardRect)
            #draw timer if provided
            if timeLeft is not None:
                timerTxt = timerFont.render(f'Time Left: {timeLeft}s', True, self.themeColors['timer'])
                screen.blit(timerTxt, (WIDTH - 170, 20))            
            if self.gameFinished and self.difficulty!='Hard':
                screen.blit(nextLevel, nextLevel_rect)
                self.drawButtons('Next', yesBtn_rect)
                self.drawButtons('Exit', noBtn_rect)                
            # add msg
            if hasattr(self, 'showWinMsg') and self.showWinMsg: screen.blit(winMsg, winMsg_rect)
            if hasattr(self, 'showNextLevelMsg') and self.showNextLevelMsg:
                screen.blit(nextLevelMsg[0], nextLevelMsg_rect[0])
                screen.blit(nextLevelMsg[1], nextLevelMsg_rect[1])
            if hasattr(self, 'showLoseMsg') and self.showLoseMsg:   screen.blit(loseMsg, loseMsg_rect)
        elif self.showingDifficulty:
            diffText = btnFont.render('Select Difficulty', True, WHITE)
            screen.blit(diffText, (WIDTH//2 - diffText.get_width()//2, 100))
            for name, rect in self.diffButtons.items(): self.drawButtons(name, rect)    
        else:
            for name, rect in self.buttons.items():
                if name == 'Difficulty':
                    diffText = f'Difficulty: {self.difficulty}'
                    self.drawButtons(diffText, rect)
                    print(diffText)
                else:   self.drawButtons(name, rect)
            score, diff = selectHighScore(self.file)
            if diff == 0 and score ==0:
                lbTxt = timerFont.render(f'No Game History Detected',True, self.themeColors['buttonText'])
            else:
                lbTxt = timerFont.render(f'Current Highest Level: {diff} {score}',True, self.themeColors['buttonText'])
            lbTxt_rect = lbTxt.get_rect(center=(WIDTH//2,160))
            screen.blit(lbTxt, lbTxt_rect)    
            currentVolumeIcon = self.volumeBtns[0] if self.musicPlaying else self.volumeBtns[1]     ## set currentVolumeIcon depending on the self.musicPlaying T/F condition
            scaledIcon = pygame.transform.scale(currentVolumeIcon, (60,60))
            screen.blit(scaledIcon, self.volumeBtnRect)
        pygame.display.update()

    def startRevealAnimation(self):
        '''reveal the cards randomly at the start'''
        self.showTargetCard = False
        gridSize = DIFFICULTIES[self.difficulty]['grid']
        revealDuration = max(1, 7 - self.level)
        
        # create a list of all card indices and shuffle it
        allIndices = list(range(len(self.cards)))       # get the indices of cards 
        random.shuffle(allIndices)
        for i in range(0, len(allIndices), gridSize):
            batchIndices = allIndices[i:i+gridSize]
            for idx in batchIndices:    # reveal the cards using the shaffled card idx list
                self.cards[idx].revealed = True
                cardFlip.play()
            self.updateDisplay()
            pygame.time.wait(int(revealDuration * 500))
            for idx in batchIndices:
                self.cards[idx].revealed = False
                cardFlip.play()
            self.updateDisplay()
        for card in self.cards: card.revealed = True    # reveal all cards one last time
        self.updateDisplay()
        pygame.time.wait(1000)
        for card in self.cards: card.revealed = False   #  hide all cards
        self.showTargetCard = True  # after animation completes, reveal the target card
        self.updateDisplay()  

    def drawButtons(self, text, rect):
        pygame.draw.rect(screen, self.themeColors['button'], rect, border_radius=15)
        btnTxt = btnFont.render(text, True, self.themeColors['buttonText'])
        btnRect = btnTxt.get_rect(center=rect.center)
        screen.blit(btnTxt, btnRect)

    def showInstructions(self):
        '''Game instructions'''
        running = True
        while running:
            screen.fill(self.themeColors['background'])
            pygame.draw.rect(screen, self.themeColors['cardBack'],(0,0,WIDTH, HEIGHT), 3)
            title = titleFont.render('Instructions',True, self.themeColors['text'])
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))       # blit title text to the screen
            for i, line in enumerate(instructions):     #   draw instuctions on the screen
                text = instructionFont.render(line, True, self.themeColors['text'])
                screen.blit(text, (50,150+ i*35))
                if i == 0:  pygame.draw.line(screen, self.themeColors['text'], (50, 150 + i*35 + text.get_height()), (text.get_width()*1.3, 150 + i*35 + text.get_height()),3)
                if i == 7:  pygame.draw.line(screen, self.themeColors['text'], (50, 150 + i*35 + text.get_height()), (text.get_width()*1.22, 150 + i*35 + text.get_height()),3)
            #draw back button
            backBtn = pygame.Rect(WIDTH//2 - 100, HEIGHT - 100, 200, 60)
            self.drawButtons("Back", backBtn)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:   pygame.quit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if backBtn.collidepoint(event.pos): 
                        btn.play()
                        running = False

    def generateNewCards(self):
        ''' Generate new cards and position each level or when new game starts  '''
        positions = self.createCardPositions()
        pairs = self.generatePairs(min(3, self.level))
        self.cards = [Cards(pairs[i], positions[i], self.cardSize) for i in range(len(pairs))]
        self.targetCard, self.targetCardRect = self.chooseTarget()
        self.startRevealAnimation()
        self.selectedCard = None     
        self.countDownActive = True #  reset countdown
        self.countDownStart = pygame.time.get_ticks()

    def is_Triggered(self):
        if self.isTriggered:
            if self.difficulty == 'Hard':
                self.difficulty = 'Normal'
                self.level = DIFFICULTIES[self.difficulty]['levels']    #get the max lvl of the previous difficulty
            else:
                self.difficulty = 'Easy'
                self.level = DIFFICULTIES[self.difficulty]['levels']    #get the max lvl of the previous difficulty   
            self.isTriggered = False
            return True
        return False

    def ifLose(self):
        self.showLoseMsg = True
        self.updateDisplay()
        pygame.time.wait(3000)
        self.showLoseMsg, self.gameActive = False, False

    def run(self):
        ''' main code to run the game   '''
        clock = pygame.time.Clock()
        FPS = 60
        running = True
        while running:
            currentTime = pygame.time.get_ticks()
            mousePos = pygame.mouse.get_pos()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:    #mouse control
                    if self.volumeBtnRect.collidepoint(event.pos):  self.toggleMusic()
                    if self.gameActive and self.countDownActive:
                        if backBtnInGame['Back'].collidepoint(event.pos):   
                            btn.play()
                            self.gameActive = False
                        for card in self.cards: #   check card select
                            if card.rect.collidepoint(event.pos) and not card.revealed and not card.matched:    self.selectedCard = card    
                    elif not self.gameActive:
                        if self.showingDifficulty:
                            for name, rect in self.diffButtons.items():
                                if rect.collidepoint(event.pos):
                                    btn.play()
                                    self.difficulty = name
                                    self.cardSize = DIFFICULTIES[name]['cardSize']
                                    self.maxLevel = DIFFICULTIES[name]['levels']
                                    self.showingDifficulty = False
                        else:
                            btn.play()
                            if self.buttons['Start'].collidepoint(event.pos):
                                self.gameActive = True
                                self.level = 1
                                self.generateNewCards()
                            elif self.buttons['Difficulty'].collidepoint(event.pos):    self.showingDifficulty = True
                            elif self.buttons['Themes'].collidepoint(event.pos):    self.showThemeMenu()
                            elif self.buttons['Icons'].collidepoint(event.pos):  self.showOptionMenu()
                            elif self.buttons['Instructions'].collidepoint(event.pos): self.showInstructions()
                            elif self.buttons['Ranking'].collidepoint(event.pos): showRanking(screen, self.themeColors)
                            elif self.buttons['Exit'].collidepoint(event.pos): pygame.quit()

            if self.gameActive:
                #calculate countdown time left
                timeLeft = self.COUNTDOWNDURATION - (currentTime - self.countDownStart) // 1000
                timeLeft = max(0, timeLeft)
                for card in self.cards:    card.hovered = card.rect.collidepoint(mousePos) and not card.revealed and not card.matched #   hover state
                if int(timeLeft) == 3:  countDown.play()
                if timeLeft <= 0 and self.countDownActive:
                    self.countDownActive = False    # time's up
                    for card in self.cards:
                        if self.targetCard == card: self.revealed = True
                    if self.selectedCard:   
                        self.selectedCard.revealed = True
                        if self.selectedCard.symbol == self.targetCard: #   check matching
                            self.selectedCard.matched = True
                            self.showNextLevelMsg = True
                            self.updateDisplay(0)
                            pygame.time.wait(3000)
                            self.showNextLevelMsg = False
                            if self.level >= self.maxLevel:# game ends, max level reached
                                self.showWinMsg = True
                                self.updateDisplay()
                                pygame.time.wait(3000)
                                self.showWinMsg = False
                                self.gameFinished = True
                                #   code to advance to the next difficuty
                                if self.difficulty!='Hard': waiting = True
                                else:   waiting = False
                                while waiting and self.gameFinished:
                                    for event in pygame.event.get():
                                        if event.type == pygame.QUIT:   pygame.quit()
                                        if event.type == pygame.MOUSEBUTTONDOWN:
                                            if yesBtn_rect.collidepoint(event.pos): 
                                                self.next = True
                                                self.isTriggered = True
                                                waiting = False
                                            elif noBtn_rect.collidepoint(event.pos): 
                                                self.exit = True
                                                waiting = False
                                    self.updateDisplay()
                                    pygame.display.flip()
                                    clock.tick(FPS)
                                 
                                if self.next:   # Advance to the next game
                                    self.saveGameHistory(self.difficulty, self.level)
                                    self.level = 1
                                    if self.difficulty == 'Easy':   self.difficulty = 'Normal'
                                    else:   self.difficulty = 'Hard'
                                    self.cardSize = DIFFICULTIES[self.difficulty]['cardSize']
                                    self.maxLevel = DIFFICULTIES[self.difficulty]['levels']
                                    self.gameActive = True
                                    self.gameFinished = False
                                    self.next = False
                                    pygame.time.delay(500)
                                    self.generateNewCards()
                                elif self.exit: #    back to menu screen if doesn't advance to the next difficulty
                                    self.is_Triggered()                              
                                    self.saveGameHistory(self.difficulty, self.level)
                                    self.gameActive = False
                                    self.exit = False         
                                    self.gameFinished = False
                                else:                       
                                    self.saveGameHistory(self.difficulty, self.level)
                                    self.gameActive = False
                                    self.exit = False         
                                    self.gameFinished = False
                            else: #next level
                                pygame.time.wait(3000)
                                self.showTargetCard = True
                                self.level +=1
                                self.generateNewCards()
                        else:
                            self.is_Triggered()
                            if self.level == 1: pass
                            else:    self.saveGameHistory(self.difficulty, self.level-1)    
                            self.ifLose() #   card not match
                    else:
                        self.is_Triggered()
                        self.ifLose()    # no card selected
                        if self.level == 1: pass
                        else:    self.saveGameHistory(self.difficulty, self.level-1)
                self.updateDisplay(timeLeft)
            else:
                if self.showingDifficulty:  self.updateDisplay()
                else:
                    self.updateDisplay()
                    title = titleFont.render('Memory Scramble!', True, self.themeColors['text'])
                    titleRect = title.get_rect(center=(WIDTH//2, 90))
                    screen.blit(title, titleRect)
                    pygame.draw.rect(screen,self.themeColors['hover'],titleRect,3,10)
                    pygame.display.update()
            clock.tick(FPS)
        pygame.quit()

    def saveGameHistory(self, difficulty, level):
        file = open(self.file,'a')
        file.write(f'{difficulty} {level}\n')
        file.close() 
   
if __name__ == '__main__':
    game = Game()
    game.run()