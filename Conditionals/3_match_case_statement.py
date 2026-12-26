day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thrusday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _: # _ acts as default case.
        print("Invalid day")

#Combining multiple values
match day:
    case 6|7:
        print("Weekend")
    case 1|2|3|4|5:
        print("Weekdays")
    case _:
        print("Invalid day")
        