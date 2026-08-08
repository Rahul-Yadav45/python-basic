# match is a conditional statement introduced in Python 3.10. It is used to compare one value against 
#multiple cases!

num = 3


match num:
    case 1:
        print("one")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case 4:
        print("four")
    case _:
        print("1 to four value ")


