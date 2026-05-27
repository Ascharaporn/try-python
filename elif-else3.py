food = int(input("กรุณากรอกราราสินค้า: "))
vai = float(input("กรุณากรอกระยะทาง: "))
mem = input("คุณเป้นสมาชิกไหม: ")
if vai <= 5:
    shop = 20
else:
    shop = 40
if mem == "y":
    shop = shop - 5
if food >= 500:
    shop = 0
total = food + shop
print(f"ค่าอากาารปกติของคุณ{food}")
print(f"ยอดรวม{total}")