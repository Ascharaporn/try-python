print("ประเภทพนักงาน")
print("กด1 ถ้าเป็นพนักงานรายวัน")
print("กด2 ถ้าเป็นพนักงานรายเดือน")

num = int(input("กรุณากรอกหมาย 1 หรือ 2: "))
#รายวัน
if num == 1:
 day = int(input("ทำงานกี่วัน: "))
 base_salary = (day * 500)
#รายเดิอน
elif num == 2:
 moun = int(input("เงินเดือนเท่าไหร่: "))
 base_salary = moun
#เชื่อมทางอื่นๆ กับทาง โอที
else:
 base_salary = 0   #ตรงนี้
 print("มึงเลือกผิดทาง!")

if base_salary > 0:#ตรงนี้
  ot = input("เคยทำโอทีไหม(y/n): ")
  if ot == "y":
   h = int(input("กี่ชั่วโมง: "))
   ot_pay = h *100
  else:
   ot_pay = 0


  #รวมผล
  total_money = base_salary + ot_pay
  print(f"นี่เงินมึง{total_money}")
  # การหักภาษี
  if total_money > 20000:
   tax = total_money *0.05
   net_salary = total_money - tax
   print(f"มึงเสียภาษี5เปอร์เซนให้บริษัท{tax}")
   print(f"เงินที่มึงจะได้รับจริงคือ: {net_salary} บาท")
  else:
   print(f"มึงรอด! รับไปเต็มๆ {total_money} บาท")
    #ติว


 