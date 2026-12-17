answer1 = input("you just woke up! you might be pretty tired but weve got things to do today soooo where do you want to go! a football game, a massage, or a trampoline park")

if answer1 == "football game":
    answer2 = input("do you want to get food? i think that there is a concestion stand around the corner")
    if answer2 == "yes":
        print("ok you go get some food!")
    elif answer2 == "no":
        print("ok you go settle in and watch the game")
    else: 
        print("answer only yes or no")

elif answer1 == "massage":
    answer3 = input("would you like a foot massage? i heard they feel really good! its ok if you font feel like one though there is other options")
    if answer3 == "yes":
        print("ok lets book an apointment.")
    elif answer3 == "no":
        print("ok we will do a neck massage i heard those also feel really good! also that what i ment by other choices")
    else:
        print("please only answer yes or no")

elif answer1 == "trampoline park":
    answer4 = input ("ok do you want to get some socks and go start jumping!")
    if answer4 == "yes":
        print("ok you go get started i will put some of our stuff in the cubbies!")
    elif answer4 == "no":
        print("ok! maybe you go put out stuff in the cubbies and then meet me at the big trampoline!")
    else:
        print("oh! please iether pick yes or no becouse thats not an option!")

else:
    print("thats not an option! please pick either neck or foot")


