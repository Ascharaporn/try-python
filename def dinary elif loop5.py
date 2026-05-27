def check_stock(amount):
    return "Warning: Low Stock!" if amount < 5 else "Stock OK"

armory_db = {}

while True:
    print("\n" + "-"*30)
    print("1: เพิ่ม/อัปเดต | 2: เช็ครายชิ้น | 3: ดูทั้งหมด | 4: ปิดระบบ")
    menu = int(input("กรุณากรอกเลขเมนู: "))

    if menu == 1:
        name = input("ชื่ออาวุธ: ")
        qty = int(input("จำนวน: "))
        armory_db[name] = qty 
        print(f"บันทึก {name} จำนวน {qty} กระบอกเรียบร้อย!")

    elif menu == 2:
        weapon = input("กรุณากรอกชื่ออาวุธที่อยากเช็ค: ")
        if weapon in armory_db:
            current_qty = armory_db[weapon]
            status = check_stock(current_qty)
            print(f"อาวุธ: {weapon} | จำนวน: {current_qty} | สถานะ: {status}")
        else:
            print("ไม่มีอาวุธนี้ในคลังครับ!")

    elif menu == 3:
        if not armory_db:
            print("คลังแสงยังไม่มีอาวุธเลยพี่")
        else:
            print("--- รายการอาวุธทั้งหมด ---")
            for name, qty in armory_db.items():
                status = check_stock(qty)
                print(f"อาวุธ: {name} | จำนวน: {qty} | สถานะ: {status}")

    elif menu == 4:
        print("ปิดระบบคลังแสง...")
        break
   
