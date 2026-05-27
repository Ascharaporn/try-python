#เราจะเขียนโค้ดสำหรับการจองที่พักดรงแรมแบบสองแบบ รวมทั้งสมาชิก ค่าเซอร์ วิซและอาหาร
try:
 print("กรุณาเลือกหมายเลขที่คุณสนใจ")
 print("1 สำหรับ ห้องธรรมดา")
 print("2 สำหรับ ห้องvip")
 sleep = int(input("กรุณากรอกหมายเลขลำดับที่คุณต้องการเลือก: "))
 if sleep == 1:
  shoud = 1500
 elif sleep == 2:
  shoud = 2500
 else:
  shoud = 0

 if shoud == 0:
   print("ไม่มีห้องนี้ค่ะ")
 else:
   night = int(input("กรุณากรอกว่าคุณจะพักกี่คืน: "))
   num = input("เป็นสมาชิกไหม(y/n): ")
   food = int(input("กรุณากรอกค่าอาหาร: "))
   total = shoud * night

   if night > 3:
    total = total * 0.9
    print("ยินดีด้วยค่ะคุณได้รับส่วนลด10เปอร์เซน")
   else:
    print("-") 

   if num == "y":
    total = total * 0.95
    print("ยินดีด้วยคุณได้รับส่วนลด5เปอร์เซน")
   else:
    print("-")

   if food > 1000:
     service = 0
     print("ยินดีด้วยคุณไม่ได้จ่ายค่าเซอร์วิซเพราะค่าอาหารเกิน1000")
   else:
     service = 100
     print("-")

 momo = total+food+service
 nono=food+service
 
 print(f"ค่าเซอร์วิซและค่าอาหาร{nono}")
 print(f"รวมค่าใช้จ่ายของค่าเช่าห้องเมื่อรวมกับคืนที่พัก{total}")
 print(f"รวมค่าใช้จ่ายทั้งหมด{momo}")

except ValueError:
 print("กรุณาเขียนอีกรอบ")
            



    
