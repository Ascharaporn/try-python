def calc_price(qty, unit_price):
    return qty * unit_price
basket = []
while True:
    print("เมนู 1 (เพิ่มสินค้าลงตะกร้า),เมนู 2 (พิมพ์ใบเสร็จและสรุปยอด),เมนู 3 (ล้างตะกร้า/เริ่มใหม่),เมนู 4 (ออก): ")
    menu = int(input("กรุณาเลือกเมนู: "))
    
    if menu == 1:
        tring = input("กรุณากรอกสินค่า: ")
        price = int(input("ราคาสินค้า: "))
        num = int(input("เป้นจำนวน: "))
        total = calc_price(price,num)
        item_info=(f"{tring} x {price} = {num}")#เอาอันนี้อัดเข้าไปในitem_info
        basket.append(item_info)#เอาitem_info อัดเข้าไปในbasket มันจะได้ใช้ในอันที่สอง เอาใส่สองเลยไม่ได้เพราะต้องผ่านบรรทัดที่15ก่อน
        print(f"เพิ่ม {tring} ลงตะกร้าแล้ว!")
        print("-" * 20)

    elif menu == 2:
     if not basket:
        print("ไม่พบ")
     else :
        for item in basket:
         print(item)
         print("-" * 20)

    elif menu == 3:
       basket.clear()
       print("ล้างตะกร้าเรียบร้อย พร้อมเริ่มใหม่!")
    elif menu == 4:
        print("ขอบคุณที่ใช้บริการ ปิดระบบ...")
        break