try:
    score = int(input("กรุณษกรอกข้อมูล: "))
    if score < 0 or score > 100:
        print("กรอกเลขตามเงื่อนไขซะ")
    else:
        if  score >= 50:
         print("แกทำดีมาก")
        else:
           print("แกทำเหี้ยมาก")
except ValueError:
   print("แกช่วยพิมดีดี ดิ")