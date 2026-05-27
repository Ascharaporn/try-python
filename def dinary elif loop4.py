def calculate_bonus(amount):
    bonus = amount * 0.1 if(amount > 1000 )else 0
    return bonus
vault_db = {}
while True:
    print("โปรดเลือกเลข โดย 1: ฝากเงิน (ลงทะเบียนลูกค้าใหม่), 2: ถอนเงิน (ลดเงินในบัญชี),3: เช็คยอด (ดูเงินทั้งหมดของคนนั้น),4: ปิดระบบ (break)")
    num = int(input("กรุณากรอกเลขที่ท่านสนใจ: "))
    
    if num == 1:
     name = input("กรุณากรอกชื่อ: ")
     money = int(input("กรุณากรอกเงินฝาก: "))
     moneys= calculate_bonus(money)
     vault_db[name] = moneys
     print("ฝากสำเร็จ!")

    elif num == 2:
      name = input("กรุณากรอกชื่อลูกค้า: ")
      if name in vault_db:
        print(f"ยอดเงินปัจจุบันของ {name} คือ {vault_db[name]} บาท")
        
        withdraw = int(input(f"ยอดเงินของคุณคือ {vault_db[name]} บาท คุณจะถอนเท่าไหร่: "))
        if withdraw <= vault_db[name]:
                vault_db[name] -= withdraw # ลบยอดเงินออกจริงๆ
                print(f"ถอนสำเร็จ! ยอดคงเหลือ: {vault_db[name]} บาท")
        else:
             print("เงินไม่พอถอนพี่!")
      else:
          print("ไม่พบชื่อลูกค้าคนนี้!")

    elif num == 3:
        name = input("ต้องการดูยอดเงินของใคร: ")
        if name in vault_db:
            print(f"คุณ {name} มียอดเงินทั้งหมด {vault_db[name]} บาท")
        else:
            print("ไม่พบข้อมูล!")
    elif num == 4:
        print("ปิดระบบธนาคารใต้ดิน...")
        break
    
  

