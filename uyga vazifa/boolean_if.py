while True:
    parol = input("Parol kiriting: ")

    if len(parol) <= 8:
        print("Parolingiz kuchsiz, iltimos qayta kiriting")
    elif len(parol) > 20:
        print("Parolingiz juda ham uzun")
    else:
        print("Parol qabul qilindi!")
        break