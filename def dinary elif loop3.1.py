def classify(years):
    return "Senior" if years >= 10 else ("Junior" if years < 10 else "Mid-level")
staff_db = {}
while True:
    menu = int(input("กรุณากรอกหมายเลขที่ต้องการ เมนู 1 (เพิ่มพนักงาน) เมนู 2 (ดูพนักงานรายคน) เมนู 3 (ดูพนักงานทั้งหมด)เมนู 4 (ออก): "))

    if menu == 1:
     name = input("กรุณากรอกชื่อ: ")
     exp = int(input("กรุณากรอกประสบการ์ณ: "))
     experience = classify(exp)# สถานะ Junior
     staff_db[name] = experience #{'k': 'Junior'}
     print(f"คุณ{name}มีประสบการ์การการทำงาน{exp}")
    
    elif menu == 2:       
         name_num = input("กรุณากรอกชื่อเพื่อเช็ค: ")
         if name_num in staff_db:
            print(f"นี่คือข้อมูลคุณ{staff_db[name_num]}")
         else:
            print("ไม่พบ")

    elif menu == 3:
       if not staff_db:
          print("ไม่พบ")
       else:
        for m,e in staff_db.items():
          print(f"ชื่อ: {m} | {e}")
    else:
       print ("ออกจากระบบ")
       break