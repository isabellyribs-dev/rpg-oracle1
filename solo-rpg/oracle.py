
d6 = {
1 : "No, and...",
2 : "No",
3 : "No, but...",
4 : "Yes, but...",
5 : "Yes",
6 : "Yes, and..."
}

    
while True:
    d6 = {
    1 : "No, and...",
    2 : "No",
    3 : "No, but...",
    4 : "Yes, but...",
    5 : "Yes",
    6 : "Yes, and..."
    }

    simple_question = input("What is your question?")
    roll_d6 = int(input("Whichv alue ddi u get?"))

    if roll_d6 in d6: 
        print("oracle responde:", d6[roll_d6]),
    else:
        print('Try again, this value is invalid')

    answer = input("Should we continue? 1 = Yes, 2 = No: ")
    if answer == "2":
        break

