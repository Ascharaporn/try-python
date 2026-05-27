try:
    print("วันนี้มีเมนูอยู๋5อย่างค่ะ")
    print("1 เมนู ข้าว")
    print("2 เมนู เส้น")
    print("3 เมนู น้ำเปล่า")
    print("4 เมนู น้ำหวาน")
    print("5 เมนู สุดคุ้ม รวมการจับคู๋อาหารจากทางร้าน")
    pop = input("กรุณากรอกเมนู 1 2 3 4 5 ตามเลขอาหาร: ")
    if pop == "1":
        price = 40
    elif pop == "2":
        price = 45
    elif pop == "3":
        price = 10
    elif pop == "4":
        price = 15
    elif pop == "5":
        price = 55
    else:
        price = 0
    if price == 0:
            print("ไม่จ่ะ")
    else:
            money = int(input("กรุณากรอกเงิน: "))
            if  money > price:
                bank = money - price
                print(f"นี่คือเงินทอนคุณจากเงิน{money}ทอน{bank}")
            elif money == price:
                print("พอดี")
            else:
                print("เงินไม่พอจาก")

except ValueError:
    print("เอาใหม่ไอ่สัส")