def check_fuel_safety(liters):
    return "DANGER: Low Fuel!" if liters < 100 else("Safe Level" if liters >= 100 else "-")
fuel_db = {}
while True:
    print ("กรุณากรอกเลขที่คุณสนใจ  เช่น เมนู 1 (เติมน้ำมันเข้าคลัง),เมนู 2 (จ่ายน้ำมันออก), เมนู 3 (เช็คสถานะด่วน), เมนู 4 (ปิดระบบ) ")
    num =int(input("กรุณษกรอกเลขที่ต้องการ: "))
    if num == 1:
        oil = input("กรุณากรอกชื่อน้ำมันที่จะเติมเข้าคลัง: ")
        number = int(input("กรุณากรอกจำนวนที่เติม: "))
        on_oil=check_fuel_safety(number)
        fuel_db[oil]=number
        print(f"เราเก้ฐข้อมูลคุณไว้เรียบร้อย")

    elif num == 2:
        nameoil = input("กรุณากรอกชื่อน้ำมันที่จะจ่าย: ")
        if nameoil in fuel_db: # เช็คก่อนว่ามีของไหม
            count = int(input("จำนวนที่จะจ่ายออก: "))#ตรงนี้ต้องจำ
            if count > fuel_db[nameoil]: # เช็คว่าถอนเกินที่มีไหม
                print("น้ำมันไม่พอจ่าย!")
            else:
                fuel_db[nameoil] -= count # ลบออกจากชื่อที่ระบุ
                print(f"จ่ายสำเร็จ! เหลือ {fuel_db[nameoil]} ลิตร")
        else:
            print("ไม่พบน้ำมันประเภทนี้ในคลัง")

    elif num == 3:
        namen = input("ระบุชื่อน้ำมันที่จะเช็ค: ")
        if namen in fuel_db:
            liters = fuel_db[namen] # ดึงยอดปัจจุบัน
            status = check_fuel_safety(liters) # ส่งยอดปัจจุบันไปเช็คความปลอดภัย
            print(f"น้ำมัน {namen} เหลือ: {liters} ลิตร | สถานะ: {status}")
        
    else:
       print("ปิดระบบ")
       break