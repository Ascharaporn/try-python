age = int(input("กรุณากรอกอายุของคุณเอง: "))
card = (input("คุณได้เอาการ์ดมาไหม(y/n): "))
locals = False

if age >=18 and card == "y":
        locals = True

if locals == True:
    print("ผ่านค่ะ")
else:
    print("ไม่ผ่าน")