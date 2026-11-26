import random as Ran
Test1=22
Words=[ "Apple", "Beach", "Chair", "Cloud", "Earth", "Great", "House", "Light", "Money", "Plant", "River", "Table", "Water", "World", "Zebra", "Bread", "Crown", "Dream", "Flame", "Globe", "Heart", "Jelly", "Knife", "Lemon", "Mango", "Noble", "Ocean", "Piano", "Queen", "Stone", "Tiger", "Union", "Vivid", "Whale", "Xenon", "Youth", "Zesty"]
EndWord= None
def Main():
    print("Welcome to Wordle!")
    RandomNum= Ran.randint(0,36)
    PickedWord=Words[RandomNum]
    print(f"In this game you have 4 tries to guess the word! it is a 5 letter word and the first letter is: {PickedWord[0]}")
    return PickedWord
result=Main()