income = int(input("กรุณากรอกรายได้: "))
pay = int(input("กรุณากรอกรายจ่าย: "))
balance = income - pay
if pay > income:
 print("ยินดีด้วยมึงวิกฤตแล้วไอ่สัส")
else:
 total = (balance/income)*100
 print(f"นี่คือเงินเหลือของคุณ{balance}นี่คือเปอร์เซนต์{total:.2f}")
 print("เก้บเงินหน่อย" if total < 10 else "ดีดี"if  total >= 50 else "กลางๆ")
 

