username = input("กรุณากรอกชื่อเกมๅ: ")
if len(username)<8:
    print("กรุณาพิมพ์ใหม่ตัวอักษรไม่ถึง8ตัว")
elif " " in username:
    print("กรุณาห้ามเว้นช่อง")
else:
    print(f"คุณตั้งชื่อเกมว่า{username}สำเร้จ")