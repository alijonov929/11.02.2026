son = int(input("1 dan 10 gacha son kiriting: "))

if 1 <= son <= 10:
    for i in range(1, 11):
        print(f"{son} x {i} = {son * i}")
else:
    print("Iltimos, 1 dan 10 gacha bo'lgan son kiriting!")