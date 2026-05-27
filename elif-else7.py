money = int(input("กรุณากรอกเงิน: "))
level = int(input("กรุณากรอกเลเวล: "))
if money >= 500 and level >= 10:
    print(" เงินพอ ซื้อได้")
elif money >= 500 and level < 500:
    print("เลเวลไม่พอ")
elif money < 500 and level >= 10:
    print("เงินไม่พอ")
else:
    print("ไม่ผ่าน")