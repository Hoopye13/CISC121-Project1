#----- Game Setup -----#
import pygame # imports all pygame modules to be used
from sys import exit # imports an exit for our game
from random import choice # imports choice to be used for a random word
import csv # imports csv for the file of all 5 letter words

pygame.init() # initializes pygame to be used

#----- Game Window -----#
screen_width = 600
screen_height = 715 # sets variables for screen size

screen = pygame.display.set_mode((screen_width, screen_height)) # sets a screen for the game using the variables
pygame.display.set_caption('Wordle at Home') # creates a name for the game

# game variables
screen_gray = (30,30,30)
gray = (110, 110, 110)
yellow = (220, 220, 160)
green = (160, 220, 160)
white = (0, 0, 0)
block_size = 115
playing = False
guess = []
answer = []
check_guess = False 
colour = [screen_gray, yellow, green] # makes a list of colours for the blocks
guess_correct = False

# creates a background
screen.fill(screen_gray)

#----- title display and info -----#
title_font = pygame.font.SysFont('Clear Sans', 100, False, True)
title = title_font.render('Wordle at Home', False, white)
title_rect = title.get_rect(center = (300, 315))

info_font = pygame.font.SysFont('Clear Sans', 30, False, False)
info = info_font.render('guess the 5 letter word (press space to begin)', False, white)
info_rect = info.get_rect(center = (300, 365))

green_info = info_font.render('green = correct letter, correct spot', False, green)
green_rect = green_info.get_rect(center = (300, 395))

yellow_info = info_font.render('yellow = correct letter, wrong spot', False, yellow)
yellow_rect = yellow_info.get_rect(center = (300, 425))

gray_info = info_font.render('gray = wrong letter, wrong spot', False, gray)
gray_rect = gray_info.get_rect(center = (300, 455))

#----- random word function -----#

def random_word(): 
    with open('five letter words.csv','r') as wordfile:
        all_words = csv.reader(wordfile) #opens the file containing all words
        chosen_word = choice(list(all_words)) # choses a random word
        answer = [i for i in chosen_word[0]] # makes that word into a list of letters to compare to guess
        return answer


#----- guess checker -----#

def guess_checker(guess, guess_correct, answer, blocks,guess_count):
    guess = [i for i in guess] # turns guess into a list to compare each letter to answers list
    print(guess, answer)
    if guess == answer: # makes it easier by comparing the full list first if they got the word right
        guess_correct = True
        for i in range((guess_count-1)*len(guess), (guess_count-1)*len(guess)+5): 
            blocks[i] = 2

    else:
        for i in range(len(guess)):
            if guess[i] == answer[i]: # if the letter is right spot and letter it makes its corresponding sqaure green
                blocks[(guess_count-1)*len(guess)+ i] = 2

            elif guess[i] != answer[i] and guess[i] in answer: # same concept but if its wrong spot right later and uses yellow to display
                blocks[(guess_count-1)*len(guess) + i] = 1

    return guess_correct, blocks # returns the if the guess is correct and the list of all blocks colours now that it is updated

#----- Block functions -----#
positions = [] # makes an empty list for the positions later on
x = 20 # sets starting x and y coordinates for blocks
y = 20

for i in range(1, 7): # this is for the columns
    for z in range(1, 6): # this is for the rows
        positions.append((x,y)) # sets each position starting from given x and y

        x += block_size # adds the blocks size to x so it can make another but further away
        if x > (screen_width - block_size): x = 20 # makes it so the x goes back to 20 if they row is to large for the screen therefore going onto the row below it

    y += block_size # same concept but for the y axis of blocks
    if y > (screen_height - block_size) : y = 20 # 

gray_block = pygame.image.load('gray_block.png')
green_block = pygame.image.load('green_block.png')
yellow_block = pygame.image.load('yellow_block.png')
block_colours = [gray_block, yellow_block, green_block] # makes a list of different coloured block pngs to use blocks list to chose correct colours to blit

def block_placer(positions, blocks):
    for i in range(0, len(positions)): # iterates through positions and blts block according to its colour
        if blocks[i] == 0:
            screen.blit(block_colours[0], positions[i])
        elif blocks[i] == 1:
            screen.blit(block_colours[1], positions[i])
        elif blocks[i] == 2:
            screen.blit(block_colours[2], positions[i])

#----- clocks -----#
clock = pygame.time.Clock() # sets frame rate 
frame_rate = 60

#----- Game Loop ------#
# creates an ifinite loop for the games code
while True:
#----- Event Handler -----#
    # checks for user input
    for event in pygame.event.get():
        # stop the game if users exits it 
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.KEYDOWN and not playing:  
            if event.key == pygame.K_SPACE: # starts the game if user presses space on the opening screen
                guess_correct = False
                playing = True 
                answer = random_word() # gets the answer for this game cycle
                guesses = [] # makes an empty list for the new guesses
                screen.fill(screen_gray) # makes screen empty
                guess_count = 0
                blocks = [0 for i in range(30)] # makes a blocks list out of 30 numbers which correspond to the colour

        if event.type == pygame.KEYDOWN and (playing == True and len(guess) >= 5 and not guess_correct): 
            if event.key == pygame.K_RETURN: # enters the guess 
                check_guess = True # sets check guess to true to run other lines later on

                if guess_count != 6:
                    guess_count += 1 # adds 1 to the guess count to keep track of number of guesses

                for char in guess: 
                    guesses.append(char) # appends current guesses letters to a list of all guesses letters to be blited on screen

                guess_correct, blocks = guess_checker(guess, guess_correct, answer, blocks, guess_count)

                if guess != answer or guess_count != 6:
                    guess = [] # sets current guess back to an empty list

        if event.type == pygame.KEYDOWN and (playing and not guess_correct): # https://www.geeksforgeeks.org/how-to-create-a-text-input-box-with-pygame/
            if event.key == pygame.K_BACKSPACE: # check for any backspaces
                guess = guess[:-1] # get text input from 0 to -1 i.e. end. 
                
            elif len(guess) < 5 and event.key != pygame.K_SPACE and event.key != pygame.K_RETURN: # Unicode standard is used for string formation
                guess += event.unicode 

        if event.type == pygame.KEYDOWN and (guess_correct or guess_count == 6): # makes it so the game can be replayed again
            if event.key == pygame.K_SPACE:
                guess_correct = False
                playing = False
                answer = random_word() # gets the answer for this game cycle
                guesses = [] # makes an empty list for the new guesses
                screen.fill(screen_gray) # makes screen empty
                guess_count = 0
                blocks = [0 for i in range(30)] # makes a blocks list out of 30 numbers which correspond to the colour
      
    if playing:
        screen.fill(screen_gray) # makes screen empty
        if check_guess: 
            check_guess = False # sets check guess back to false if its true so it only runs once
        
        block_placer(positions, blocks) # places all the blocks in their positions

        #----- blits answer after game (if not gotten already) -----#
        if guess_correct or guess_count == 6: 
            answer_surf = info_font.render(f'Answer = {"".join(answer)}', True, (255, 255, 255), screen_gray) # joins the answer as 1 word by making an empty string and basically appending the letters into it
            answer_rect = answer_surf.get_rect(center = (screen_width/2, screen_height/2))
            screen.blit(answer_surf, answer_rect) # blits it dead center of the screen

        #----- blits current guess -----#
        for i in range(len(guess)): # blits current guess as its written
            guess_surf = title_font.render(guess[i], True, (255, 255, 255), screen_gray)
            guess_rect = guess_surf.get_rect(center = positions[(guess_count*5) + i])
            screen.blit(guess_surf, (guess_rect.x + 50, guess_rect.y + 50))

        #----- blits all previous guesses -----#
        if guess_count > 0:
            for i in range(len(guesses)): # uses answer becuase guess is only equal to number of letters on screen whereas answer is always equal to the full length of 1 guess
                letters_surf = title_font.render(guesses[i], True, (255, 255, 255), colour[blocks[i]]) # makes each letter its own surface to be blitted
                letters_rect = letters_surf.get_rect(center = positions[i])
                screen.blit(letters_surf, (letters_rect.x + 50, letters_rect.y + 50)) # blits all previous letters from previous guesses

    elif not playing:
        # blits all info needed to understand the game if its not in playing mode
        screen.blit(title, title_rect)
        screen.blit(info, info_rect)
        screen.blit(green_info, green_rect)
        screen.blit(yellow_info, yellow_rect)
        screen.blit(gray_info, gray_rect)
         
    pygame.display.update()
    clock.tick(frame_rate) # clock ticky tick with frame rate