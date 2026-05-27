    
def assign_rank(exp):
    return "Underboss" if exp > 100 else ("Soldier" if exp > 50 else "Associate")

mafia_family = {} 
while True:
    print("\n" + "-"*20)
    print("เลือก1  เพื่อเพิ่มสมาชิก เลือก2 เพื่อดูรายชื่อสมาชิก เลือก3 เพื่อปิดโปรแกรม")
    user = int(input("กรุณากรอกเลข: "))

    if user == 1:
        name = input("กรุณากรอกชื่อ: ")
        ex = input("กรุณากรอกประสบการ:")

        rank = assign_rank(int(ex))#ใส่อิ้นได้เลยโดยบรรทัดที่13ไม่ได้กำหนด
        mafia_family[name] = rank
        print(f"สวัสดีค่ะคุณ{name}เราได้เพิ่มรายชื่อเข้าแล้วนะคะ")

    elif user == 2:
        if not mafia_family:
            print("แก๊งเรายังไม่มีสมาชิกเลยพี่!")
        else:
          for n,e in mafia_family.items():
           print(f"{n} | ตำแหน่ง: {e}")

    elif user == "3":
        break
    else:
        print("กรุณากดเลข 1, 2 หรือ 3 เท่านั้นพี่!")
    