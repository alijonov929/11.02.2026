while True:
    parol = input("Parol kiriting: ")

    if len(parol) <= 8:
        print("Parolingiz ish bermadi  boshqattan  kiriting")
    elif len(parol) > 20:
        print("Parolingiz juda katta")
    else:
        print("Parol qabul qilindi!")
        break
    