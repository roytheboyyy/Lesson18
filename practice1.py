#project 1 is homework.(this one)
def Change(ch):
    ask = int(input("enter how much you paid"))
    ch = int(input("how much is the original price"))
    if ask < ch:
        print("not enough paid")
    elif ask == ch:
        print("you paid exactly the ammount which means no change")
    else:
        print("your change is")
        return ask - ch
Change(0)

