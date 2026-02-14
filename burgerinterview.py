# question 1
burgers = input("How many burgers have you eaten in the past week? Answer with a number please!")


if int(burgers) == 0:
    print("Wow! This guy is a lame burger hater! Booooo!")


if int(burgers) == 1:
    print("A burger a week makes the world go around!")
    burgerAsk = input("Would you rather eat a krabby patty or a big mac?")
    if burgerAsk == "krabby patty":
        print("Nay matey! No secret formula here Plankton!")
    else:
        print("Big macs are objectively worse than whoppers! Your burger knowledge is lacking!")

# having trouble getting blocks of code to separate themselves into their own instances

elif int(burgers) < 5:
    print("Less than five burgers a week? You need to get those numbers up you burger chump!")
    manyBurgerAsk = input("Do you not enjoy burgers or something? Yes or no?")
    if manyBurgerAsk == "yes":
        print("Lies! Someone get this deviant out of my sight!")
    else:
        print("Seriously man, what is wrong with you? Without burgers there would be no life!")

elif int(burgers) < 20:
    print("Something is seriously, seriously wrong with you. Seek help immediately.")

else:
    print("Alright man, we all love burgers but anything more than 5 a week is just... too much.... Re-evaluate your life please...")
    maxBurgerAsk = input("Why do you eat so many burgers? Is everything okay in your life? Yes or no?")
    if maxBurgerAsk == "yes":
        print("Well then don't let me stop you from eating more burgers! Nomnomnomnom!")
    else:
        print("Well it sounds like to me you need even MORE burgers! NOM NOM NOM NOM NOM!")

# why does this string always brute force itself into the code
foodAsk = input("Okay, maybe you don't like to eat burgers. Instead do you prefer pasta or fried chicken?")


# questions 2 and 3
if foodAsk == "pasta":
    print("So you would rather eat pasta than burgers? You actually disgust me!")

    pastaAsk = input("Do you prefer linguini or rigatoni?")
    if pastaAsk == "linguini":
        print("Hmmm, I like Linguini too because that was the guy in Ratatouille's name, so I'll let it slide.")
    elif pastaAsk.lower() == "rigatoni":
        print("Rigatoni?? You're a wannabe italian! Get out of my face!")


if foodAsk.lower() == "fried chicken":
    print("Okay honestly the only thing better than burgers is fried chicken so maybe you're not so bad after all!")
    
    chickenAsk = input("Do you prefer KFC or Popeyes?")
    if chickenAsk.lower() == "popeyes":
        print("Correct answer! This guy knows his fried chicken! Burger sins absolved!")
    elif chickenAsk.lower() == "kfc":
        print("Nevermind! You are a chump after all! KFC sucks! Eat more burgers!")




