wanted_db = {}
while True:
    user = input("-กรุณากรอกชื่อคนร้าย หรือพิมexitเพื่อหยุดระบบ-: ")
    if user == "exit":
        break
    Bounty = int(input(f"ค่าหัวนักโทษของ{user}: "))
    wanted_db[user] =  Bounty
    data = input("คุณต้องการดูข้อมูลของใคร: ")
    if data in wanted_db:
      print(f"ค่าหัวของ{data}คือ{wanted_db}")
    else:
     print(f"ไม่พบขข้อมูลบุคคลนี้")
