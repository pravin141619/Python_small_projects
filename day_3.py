print("welcome to treasure island game!!!")
input1=input("Do you want to go Left or Right?")
input1=input1.lower()
#print(input1)
if input1 == "left":
    input2=input("Do you want to swim or wait")
    input2=input2.lower()
    if input2 == "wait":
        input3=input("which door? Red blue or yellow")
        input3=input3.lower()
        if input3 == "yellow":
            print("YOU WON!!!!")
        else:
            print("Game Over")
    else:
        print("Sorry, Game over!!")
else:
    print("Game Over!!!")