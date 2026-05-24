cat_voicelines = (
    "Meow! (Hello!)",
    "Meow meow (I'm happy!)",
    "Mrow wow (I'm hungry!)", 
    "*Purrs* (I love you!)", 
    "Mow wrow (Let's play!)", 
    "Meow meow... (I'm sleepy...)",
    "Me..ow.. (I'm sorry...)",
    "Mow... (I'm sad...)",
    "Mrow... (Ouch...)")

player_choices = ("Feed", "Pet", "Play With", "Brush", "Talk To", "Scold")

def start_game():
    is_running = True
    happiness_points = 50

    print("-------HELLO, AND WELCOME!-------\n")
    print("Your goal is to bring your kitty to 100 Happiness.")
    print("You can do this by interacting with your kitty and making the correct choices.")
    print("If your kitty's Happiness reaches 0 or below, you lose the game!")
    print("Let's begin!\n")

    while is_running:
        cat_name = input("What is your cat's name? ").title().strip()

        if not cat_name:
            print("Your cat must have a name!\n")

        else: 
            print(f"Your kitty's name is {cat_name}. What a purrfect name!\n")
            break

    print(f"{cat_name} looks up at you with anticipation!")
    print("You can Feed, Pet, Play With, Brush, Scold, or Talk To your kitty.\n")

    while is_running:
        player_choice = input(f"\nWhat will you do with {cat_name}? ").title().strip()
        #winning condition

        if player_choice in player_choices:
            print(f"You've chosen to {player_choice} your kitty.\n")

            #feed cat
            if player_choice == "Feed":
                while is_running:
                    food = input(f"What will you feed {cat_name}? Kibble, chicken, or broccoli? ").title().strip()

                    if not food:
                        print("You must make a choice!\n")

                    #feed kibble: + happiness
                    elif food == "Kibble":
                        print(f"\n{cat_name} circles around your feet excitedly!")
                        print(f"When you place the bowl down, {cat_name} gobbles up the {food}!\n")
                        print(f"{cat_name}: {cat_voicelines[1]}")
                        print("Your kitty is nice and full. That sure hit the spot!\n")
                        
                        happiness_points += 20

                        print("Happiness increased by 20!")
                        print(f"Happiness: {happiness_points}")
                        break

                    #feed chicken: + happiness
                    elif food == "Chicken":
                        print(f"\n{cat_name} can smell the {food}, it smells so good!")
                        print("Your kitty stands up on their hind legs and begins to beg. How cute!\n")
                        print(f"{cat_name} scarfs the {food} down and begins to purr loudly.")
                        print(f"{cat_name}: {cat_voicelines[3]}\n")

                        happiness_points += 25

                        print("Happiness increased by 25!")
                        print(f"Happiness: {happiness_points}")
                        break
                        
                    #feed brocolli: - happiness    
                    elif food == "Broccoli":
                        print(f"\n{cat_name} sniffs the {food} and cautiously takes a bite.")
                        print("Your kitty recoils in disgust! How could you?\n")
                        print(f"Refusing to take another bite, {cat_name} just sits and looks up at you in disappointment, still hungry.")
                        print(f"{cat_name}: {cat_voicelines[2]}")

                        happiness_points -= 25

                        print("\nHappiness decreased by 25!")
                        print(f"Happiness: {happiness_points}")
                        break

            #pet cat: + happiness
            elif player_choice == "Pet":
                print(f"You stroke {cat_name} gently.\n")
                print(f"{cat_name}: {cat_voicelines[3]}")
                print(f"{cat_name} is making biscuits, how cute!\n")

                happiness_points += 15

                print("Happiness increased by 15!")
                print(f"Happiness: {happiness_points}")

            #play with cat
            elif player_choice == "Play With":
                toys = input(f"Which toy would you like to play with {cat_name}? Wand Toy, Laser Light, Hand: ").title().strip()
                if not toys:
                    print("You must make a choice!")
                
                #wand toy: + happiness
                elif toys == "Wand Toy":
                    print("\nYou pull out a wand toy and wave it around!")
                    print(F"{cat_name}: {cat_voicelines[4]}\n")
                    print(f"{cat_name} crouches low to the ground and then pounces!")
                    print("Your kitty misses again and again, but eventually... They've caught the toy!\n")
                    print(f"Triumphantly, {cat_name} carries the wand toy in their mouth.")
                    print(f"{cat_name} had fun playing with you!")

                    happiness_points += 20

                    print("\nHappiness increased by 20!")
                    print(f"Happiness: {happiness_points}")
                
                #laser light: + happiness
                elif toys == "Laser Light":
                    print(f"\nYou aim the laser light at the wall above {cat_name}.")
                    print(f"{cat_name} begins chasing the laser light!\n")
                    print(f"Determined, {cat_name} does everything they can to catch that elusive red dot!")
                    print(f"After a while, {cat_name} plops over on their side, exhausted. Maybe next time!\n")
                    print(f"{cat_name}: {cat_voicelines[5]}")

                    happiness_points += 15

                    print("\nHappiness increased by 15!")
                    print(f"Happiness: {happiness_points}")
                
                #hand: - happiness
                elif toys == "Hand":
                    print(f"\nYou decide to just play with {cat_name} with your hand.")
                    print(f"You move it back and forth to try and get {cat_name} to play.\n")
                    print(f"It goes well at first, but {cat_name} starts to get too excited.")
                    print("Your kitty accidentally plays a little too rough and scratches your hand.\n")
                    print(f"{cat_name}: {cat_voicelines[6]}")
                    print(f"Feeling bad, {cat_name} stops playing and heads to another room to give you space.\n")

                    happiness_points -= 10

                    print("Happiness descreased by 10 points!")
                    print(f"Happiness: {happiness_points}")

            #brush cat
            elif player_choice == "Brush":
                while is_running:
                    brush_hardness = input(f"Will you brush {cat_name} hard or soft? ").title().strip()
                    if not brush_hardness:
                        print("You must make a choice!")

                    #brush cat softly: + happiness
                    elif brush_hardness == "Soft":
                        print(f"\n{cat_name} stretches out and purrs happily!")
                        print(f"It feels so nice on your kitty's fur!\n")
                        print(f"{cat_name} slow blinks and looks up at you with love.\n")

                        happiness_points += 20

                        print("Happiness increased by 20!")
                        print(f"Happiness: {happiness_points}")
                        break

                    #brush cat too hard: - happiness
                    elif brush_hardness == "Hard":
                        print(f"You're brushing too hard and pull out some of {cat_name}'s hair by accident...")
                        print(f"{cat_name}: {cat_voicelines[8]}\n")
                        print(f"{cat_name} tolerates the brushing the best that they can.\n")

                        happiness_points -=15

                        print("Happiness decreased by 15!")
                        print(f"Happiness: {happiness_points}")
                        break

            #talk to cat        
            elif player_choice == "Talk To":
                print(f"{cat_name}'s ears prick up as you talk.")
                print(f"{cat_name}: {cat_voicelines[0]}\n")
                print(f"Your kitty likes the sound of your voice!")
                print("You two share a sweet conversation <3.\n")

                happiness_points += 10

                print("Happiness increased by 10!")
                print(f"Happiness: {happiness_points}")
                
            #scold cat: - happiness
            elif player_choice == "Scold":
                scold = input(f"How will you scold {cat_name}? Gentle or harsh?: ").title().strip()
                if not scold:
                    print("You must make a choice!")
                
                #scold gentle: - happiness
                elif scold == "Gentle":
                    print(f"\nYou gently scold {cat_name} for something they did wrong.")
                    print(f"{cat_name}: {cat_voicelines[7]}\n")
                    print("Your kitty recognizes their mistake and is sorry.")
                    print(f"{cat_name} will do their best not to do that anymore.\n")

                    happiness_points -= 15

                    print(f"Happiness decreased by 15!")
                    print(f"Happiness: {happiness_points}")

                #scold harsh: - happiness
                elif scold == "Harsh":
                    print(f"\nYou scold {cat_name} overly harshly.")
                    print(f"{cat_name} turns away from you and looks down sadly.")
                    print(f"{cat_name}: {cat_voicelines[6]}\n")
                    print("Your kitty doesn't understand why you are so upset...")
                    print(f"Feeling unwanted, your kitty goes in the other room to be alone.\n")
                    print(f"{cat_name}: {cat_voicelines[7]}\n")

                    happiness_points -= 50

                    print("Happiness decreased by 50!")
                    print(f"Happiness: {happiness_points}")

        if happiness_points >= 100:
            print(f"{cat_name} has reached {happiness_points} Happiness!")
            print(f"{cat_name}: {cat_voicelines[3]}\n")
            print(f"{cat_name} snuggles with you on your lap, purring before falling alseep.")
            print("Thank you for taking such good care of your kitty!\n")
            print("-------------------------------------------------------------------------")

            #play again
            play_again = input("Would you like to play again? Yes or No: ").title().strip()

            if not play_again:
                print("You must make a choice!")

            elif play_again == "Yes":
                start_game()

            elif play_again == "No":
                print("Thank you so much for playing!")

        #losing condition
        elif happiness_points <= 0:
            print(f"\n{cat_name} has reached {happiness_points} Happiness!\n")
            print(f"Oh no! {cat_name} has run away!")
            print("Poor thing...\n")
            print("Please take better care of your kitty next time...")    
            print("----------------------------------------------------------")

            #play again
            play_again = input("\nWould you like to play again? Yes or No: ").title().strip()

            if not play_again:
                print("You must make a choice!")

            elif play_again == "Yes":
                start_game()

            elif play_again == "No":
                print("\nThank you so much for playing!") 
                break

        elif not player_choice in player_choices: 
            print("You must make a choice!")
    
start_game()        