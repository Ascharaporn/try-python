def calculate_priority(speed):
    return "Gold (Unlimited)" if speed >=  1000 else("Silver (High Speed)"if speed >= 500 else "Bronze (Standard)")
user_db = {}
while True:
    print("เมนู 1 (ลงทะเบียนผู้ใช้,เมนู 2 (ตรวจสอบสถานะ),เมนู 3 (รายชื่อผู้ใช้ทั้งหมด),เมนู 4 (ออก): ")
    num = int(input("กรุณากรอกเลขที่ต้องการ: "))
    if num == 1:
     user = input("กรุณากรอกชื่อ:  ")
     fats = int(input("กรุณากอรกความเร็ว: "))
     fats_strat = calculate_priority(fats)
     user_db[user] = fats_strat
     print(f"บันทึกชื่อ {user} เรียบร้อย!")
    
    elif num == 2:
       name = input("กรุณากอรกชื่ออเพื่อเช็ค: ")
       if name in  user_db:
          print(f"นี่คือลำดับสมาชิกคุณ {name} ลำดับสมาชิกคือ:{user_db[name]}")
       else:
            print("ไม่พบชื่อนี้ในระบบ")

    elif num  == 3:
       if not user_db:
            print("ยังไม่มีข้อมูลผู้ใช้")
       else:
            print("--- รายชื่อผู้ใช้ทั้งหมด ---")
            for user, level in user_db.items(): # ต้องมี .items()
                print(f"ชื่อ: {user} | ระดับ: {level}")
    else:
        print(f"เลิกเรียน Python ไปลุย Network")
       


