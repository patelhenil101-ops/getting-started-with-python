my_dict={"Alex":78, "John":89, "Aiden":64, "Mason":92}

classaverage = (78+89+64+92)//4
print("The class average is:", classaverage)

maximumscore=(my_dict["Mason"])
print("The highest scorer is mason:", maximumscore)

minimumscore=(my_dict["Aiden"])
print("The person with the lowest score is:", minimumscore)

user=input("Enter the name of the student to know their mark:")
if user=="Alex":
    print(my_dict["Alex"])
elif user=="John":
    print(my_dict["John"])
elif user=="Aiden":
    print(my_dict["Aiden"])
elif user=="Mason":
    print(my_dict["Mason"])
else:
    print("Sorry, student not found, please try again with the correct name.")