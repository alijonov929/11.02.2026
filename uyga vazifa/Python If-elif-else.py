ball = int(input("Test bahosini kiriting (0-100): "))
if ball < 0 or ball > 100:
    print("Xatolik")
elif ball >= 90:
    print("Sizning bahoyingiz: A")
elif ball >= 80:
    print("Sizning bahoyingiz: B")
elif ball >= 70:
    print("Sizning bahoyingiz: C")
elif ball >= 60:
    print("Sizning bahoyingiz: D")
else:
    print("Sizning bahoyingiz: F")

a = int(input("Son kiriting: "))

