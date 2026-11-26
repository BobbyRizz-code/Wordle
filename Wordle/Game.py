from Main import EndWord
from Main import Test1
from Main import result
EndWord = result
print(Test1)
def Game():
    print("Please input first word")
    First_Word=input()
    if First_Word == EndWord:
        print("Right!")
    else:
        print("Wrong")
        if First_Word[0] == EndWord[0]:
            print("First Letter Right")
        if First_Word[1] == EndWord[1]:
            print("Second Letter Right")
        if First_Word[2] == EndWord[2]:
            print("Third Letter Right")
        if First_Word[3] == EndWord[3]:
            print("Fourth Letter Right")
        if First_Word[4] == EndWord[4]:
            print("Fifth Letter Right")
        print("Second Word?")
        Second_Word=input()
        if Second_Word == EndWord:
            print("Right!")
        else:
            print("Wrong")
            if Second_Word[0] == EndWord[0]:
                print("First Letter Right")
            if Second_Word[1] == EndWord[1]:
                print("Second Letter Right")
            if Second_Word[2] == EndWord[2]:
                print("Third Letter Right")
            if Second_Word[3] == EndWord[3]:
                print("Fourth Letter Right")
            if Second_Word[4] == EndWord[4]:
                print("Fifth Letter Right")
            print("Third?")
            Third_Word=input()
            if Third_Word == EndWord:
                print("Right!")
            else:
                if Third_Word[0] == EndWord[0]:
                    print("First Letter Right")
                if Third_Word[1] == EndWord[1]:
                    print("Second Letter Right")
                if Third_Word[2] == EndWord[2]:
                    print("Third Letter Right")
                if Third_Word[3] == EndWord[3]:
                    print("Fourth Letter Right")
                if Third_Word[4] == EndWord[4]:
                    print("Fifth Letter Right")
                print(f"Wrong")
                print("Fourth?")
                Fourth_Word=input()
                if Fourth_Word == EndWord:
                    print("Right!")
                else:
                    if Fourth_Word[0] == EndWord[0]:
                        print("First Letter Right")
                        if Fourth_Word[1] == EndWord[1]:
                                print("Second Letter Right")
                        if Fourth_Word[2] == EndWord[2]:
                                print("Third Letter Right")
                        if Fourth_Word[3] == EndWord[3]:
                                print("Fourth Letter Right")
                        if Fourth_Word[4] == EndWord[4]:
                                print("Fifth Letter Right")
                        print(f"Wrong Gameover it was: {EndWord}")
                        print("Run Game.py Again to play!")
Game()