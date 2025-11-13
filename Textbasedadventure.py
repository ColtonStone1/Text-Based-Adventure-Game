import os 
os.system('clear')

#Beginning/Intro.
def intro(): 
    print(" You are camping in the woods with your friends.\n they suddenly begin to vanish one by one.\n you sit by the fire awaiting their return,\n some time passes and you spot a masked slasher in the woods.\n You can run into a nearby cabin, or run off into the woods.\n What will you do?")
   
    choice1 = input(" Woods Or Cabin? ").lower()
    
    if choice1 == "cabin":
        cabin()
    
    elif choice1 == "woods":
        woods()
        
    else: print(" enter a valid choice. ")

# The Woods (First Choice)
def woods():
    print(" You run into the woods, you spot a split trail, the left one leads to a cave, the right leads to a road.\n Which path will you take? ")
    
    choice2 = input(" Take the left or the right? ").lower()
    
    if choice2 == "left":
        cave()
    
    elif choice2 == "right":
        road()
    
    else: print(" enter a valid choice. ")
    
# The Cabin (First Choice)
def cabin():
    print(" Inside the cabin, you find yourself in a living room, the slasher is trying to break in, what do you do? ")
    
    choice3 = input(" FIGHT OR HIDE? ").lower()
    
    if choice3 == "fight":
        gameover(" you were easily overpowered by The Slasher and slashed.")
        
    elif choice3 == "hide":
        kitchen()
        
    else: print(" enter a valid choice. ")
    
# The Cave (Second Choice)
def cave():
    print(" You find yourself inside a damp cave, he is coming for you, what do you do? ")
    
    choice4 = input(" Attack or Run? ").lower()
    
    if choice4 == "attack":
        gameover(" you were overpowered by The Slasher and slashed. ")
    
    elif choice4 == "run":
        gameover(" there was nowhere to run and you were slashed. ")
    
    else: print(" enter a valid choice. ")
    
# The Road (Second Choice)
def road():
    print(" You are on a empty road, but the faint sound of cars can still be heard, you feel a sense of relief wash over you, but you aren't out yet, what do you do? ")
    
    choice5 = input(" Hitchhike or Walk? ").lower()
    
    if choice5 == "hitchhike":
        escaped(" A car approached and gave you a ride out of the camp. ")
        
    elif choice5 == "walk":
        gameover(" The Slasher caught up to you before you could escape and you were slashed. ")
        
    else: print(" enter a valid choice. ")
    
# The Kitchen (Third Choice)
def kitchen():
    print(" You were not found, you are now in the kitchen, you can go into the basement or go outside, you have no idea where the slasher went. ")
    
    choice6 = input(" Backdoor or Basement? ").lower()
    
    if choice6 == "basement":
        gameover(" The Slasher was waiting for you in the basement, you've been slashed. ")
    
    elif choice6 == "backdoor":
        outside()
        
    else: print(" enter a valid choice. ")
    
# The Backyard/Outside (Fourth Choice)
def outside():
    print(" You are now in the backyard, you can either try to wait out the night here or run for the exit of the campgrounds. ")
    
    choice7 = input(" Wait or Run? ").lower()
    
    if choice7 == "wait":
        gameover(" The Slasher had the time to find you and you were slashed. ")
        
    elif choice7 == "run":
        escaped(" The Slasher could not find you and you left the campground. ")
        
    else: print(" enter a valid choice. ")
    
# Win/Escape
def escaped(reason):
    print("\nYou Escaped... " + reason)
    play_again()
    
# Game Over (Slashed)
def gameover(reason):
    print("\nGAME OVER: " + reason)
    play_again()
    
# Play Again?
def play_again():
    choice8 = input("\nDo you want to play again? (yes/no): ").lower()
    if choice8 == "yes":
        intro()
    else:
        print("Thank You For Playing, Farewell.")
        
# Begin The Game.
intro()