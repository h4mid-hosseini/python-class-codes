
def name_converter(name):
    a = "welcome"
    b = " Mister"
    print(a + b + name)
    return a + b + name


def moadel(dini_score, olom_score, riazi_score, name):
    total = dini_score + olom_score + riazi_score
    result = total / 3
    print(result)
    
    if result == 14 and name_converter(name) == "reza":
        print("Ghabool shodi")
    else:
        print("Ghabool Nashodi")

moadel(17, 12, 13, "rEzA")
