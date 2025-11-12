import time

game = True
while game:
    print ("Welcome to Jeopardy. Your are playing to earn Gold and become a millionare.\n")
    time.sleep (1)
    gold_total = 0
    print ("You will be answering questions from many categories and as the questions get harder the more gold you get!\n")
    name = input("Please enter your name below.\n")

    print("Nice to meet you   " + name + "\n" )
    time.sleep (1)


    grid = [
        ["Reptiles", "Mammals", "Insects"],
        ["2 Gold Coins","2 Gold Coins","2 Gold Coins"],
        ["4 Gold Coins","4 Gold Coins","4 Gold Coins"],
        ["6 Gold Coins","6 Gold Coins","6 Gold Coins"],
        ["8 Gold Coins","8 Gold Coins","8 Gold Coins"],
    ]
    count = 9
    run = True
    while run :

        print ("   " + grid [0][0] + "    |     " + grid [0][1] + "      |     " + grid [0][2] )
        print ("------------------------------------------------------")
        print (grid [1][0] + "   |   " + grid [1][1] + "   |   " + grid [1][2] )
        print ("------------------------------------------------------")
        print (grid [2][0] + "   |   " + grid [2][1] + "   |   " + grid [2][2] )
        print ("------------------------------------------------------")
        print (grid [3][0] + "   |   " + grid [3][1] + "   |   " + grid [3][2] )
        print ("------------------------------------------------------")
        print (grid [4][0] + "   |   " + grid [4][1] + "   |   " + grid [4][2] )
        print ("------------------------------------------------------")

        print ()
        category = input ("Choose a category. \n")
        print ()
        gold = input ("Choose gold amount. \n")
        print ()
        category = category.capitalize()


        if grid[0][0].__contains__(category): # reptiles
            if grid [1][0].__contains__(gold):
                answer = input (" Reptiles are _______. \n A) Warm-Blooded \n B) Cold Blooded \n C) Depends on skin color  \n D) They dont exist. \n\n Enter your choice \n ")
                answer = answer.capitalize()
                print()
                if answer == "B" or answer.__contains__("Cold"):
                    print ("Correct")
                    gold_total += 2
                else: 
                    print ("Incorrect")
                grid [1][0] = ("--------------")
                count += 1
                    
            if grid [2][0].__contains__(gold):
                answer = input ("Which is the largest reptile on Earth? \n A. Saltwater Crocodile \n B. Bearded dragons\n C. Alligator \n D. Your Mom \n\n Enter your choice\n")
                answer = answer.capitalize()
                print()
                if answer == "A" or answer.__contains__("Salt"):
                    print ("Correct")
                    gold_total += 4
                if answer == "D" or answer.__contains__("Mom"):
                    print ("    wow.   ")
                else: 
                    print ("Incorrect")
                grid [2][0] = ("--------------")
                count += 1

            if grid [3][0].__contains__(gold):
                answer = input ("Name the longest reptile? \n A. Venomous snake \n B. Saltwater crocodile \n C. Reticulated Python \n D. Toothless \n\n Enter your choice\n")
                answer = answer.capitalize()
                print()
                if answer == "B" or answer.__contains__("Ret"):
                    print ("Correct")
                    gold_total += 6
                if answer == "D" or answer.__contains__("To"):
                    print ("I love that movie :) !!!!!")
                else: 
                    print ("Incorrect")
                grid [3][0] = ("--------------")
                count += 1

            if grid [4][0].__contains__(gold):
                answer = input ("Most reptiles are active during the ____? \n A Dusk \n B. Morning \n C. Afternoon \n D. Day \n\n Enter your choice \n ")
                answer = answer.capitalize()
                print()
                if answer == "D" or answer.__contains__("Day"):
                    print ("Correct")
                    gold_total += 8
                if answer == "B" or answer.__contains__("M"):
                    print ("The answer was day but i get it.")
                else: 
                    print ("Incorrect")
                grid [4][0] = ("--------------")
                count += 1


        elif grid[0][1].__contains__(category): #mammals
            if grid [1][1].__contains__(gold):
                answer = input ("What is a group of cats called.\n A. Pack. \n B.Murder. \n C.Clowder \nD. Flock \n\n Enter your choice \n")
                answer = answer.capitalize()
                print()
                if answer == "C" or answer.__contains__("Cl"):
                    print ("Correct")
                    gold_total += 2
                else: 
                    print ("Incorrect")
                grid [1][1] = ("--------------")
                count += 1


            if grid [2][1].__contains__(gold):
                answer = input ("What land animal has the most powerful bite?\n A. Wolf \n B. Crocodile \n C. Hippopotamus \n D. Lion \n\n Enter your choice\n ")
                answer = answer.capitalize()
                print()
                if answer == "C" or answer.__contains__("Hippo"):
                    print ("Correct")
                    gold_total += 4
                else: 
                    print ("Incorrect")
                grid [2][1] = ("--------------")
                count += 1

            if grid [3][1].__contains__(gold):
                answer = input ("What is the smallest mammal in the world ?\n A. Rabbit \n B. Bumblebee Bat \n C. Squirrel \n D. Unicorn \n\n Enter your choice\n ")
                answer = answer.capitalize()
                print()
                if answer == "B" or answer.__contains__("Bumb"):
                    print ("Correct")
                    gold_total += 6
                else: 
                    print ("Incorrect")
                grid [3][1] = ("--------------")
                count += 1


            if grid [4][1].__contains__(gold):
                answer = input ("Polar bears can smell seals underneath compacted snow from up to how many meters away?\n A. 50m away \n B. 100m away\n C. 150m away \n D. 1km away \n\n Enter your choice\n ")
                answer = answer.capitalize()
                print()
                if answer == "B" or answer.__contains__("10"):
                    print ("Correct")
                    gold_total += 8
                else: 
                    print ("Incorrect")
                grid [4][1] = ("--------------")
                count += 1


        elif grid[0][2].__contains__(category): #insects
            if grid [1][2].__contains__(gold):
                answer = input ("What is the loudest insect in the world? \n A. Cicada \n B. Cricket \n C. Bee \n D. Your sibling \n \n Enter your choice\n")
                answer = answer.capitalize()
                print()
                if answer == "A" or answer.__contains__("Ci"):
                    print ("Correct")
                    gold_total += 2
                if answer == "D" or answer.__contains__("Y"):
                    print ("Very funny....")
                else: 
                    print ("Incorrect")
                grid [1][2] = ("--------------")
                count += 1


            if grid [2][2].__contains__(gold):
                answer = input ("What is the largest butterfly in the UK?\n A. Painted Lady Butterfly \n B. Purple Emporer \n C.Peacock Butterfly \n D. Swallowtail Butterfly \n\n Enter your choice\n")
                answer = answer.capitalize()
                print()
                if answer == "A" or answer.__contains__("Sw"):
                    print ("Correct")
                    gold_total += 4
                else: 
                    print ("Incorrect")
                grid [2][2] = ("--------------")
                count += 1

            if grid [3][2].__contains__(gold):
                answer = input ("How many days (on average) does a bumblebee live for? \n A. 1 \n B. 19 \n C. 28 \n D. 36 \n\n  Enter your choice\n")
                answer = answer.capitalize()
                print()
                if answer == "C" or answer.__contains__("Twenty"):
                    print ("Correct")
                    gold_total += 6
                else: 
                    print ("Incorrect")
                grid [3][2] = ("--------------")
                count += 1

            if grid [4][2].__contains__(gold):
                answer = input ("What part of its body does a housefly use to taste things? \n A.  With their feet. \n B. With a special organ on their abdomen. \n C. With their mouthparts. \n D. With their antennae. \n \n Enter your choice\n")
                answer = answer.capitalize()
                print()
                if answer == "A" or answer.__contains__("Abdomen"):
                    print ("Correct........\n Ew.")
                    gold_total += 8
                    print (gold_total)
                else: 
                    print ("Incorrect")
                grid [4][2] = ("--------------")
                count += 1
        

        else:
            print ("Try Again")
        time.sleep (1)
        print ()

        if count == 12:
            run = False 
            print ("Game Over. You finished all the questions.\n")
            time.sleep (1)
            print ("Total Gold: " + str(gold_total))
            retry = input ("Do you want to try again?")
            retry = retry.capitalize()
            if retry == "No" or retry.__contains__("N"):
                game = False
    


        time.sleep (1)
        print()
