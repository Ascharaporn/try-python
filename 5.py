# 1. สร้าง Dictionary ว่าง (ใช้ปีกกา {})
student_data = {}

count = 0
while count < 3:
    name = input(f"ชื่อคนที่ {count+1}: ")
    score = int(input(f"คะแนนของ {name}: "))
    
    # 2. การเก็บข้อมูลลง Dictionary
    # วิธีคือ: student_data["ชื่อ"] = คะแนน
    student_data[name] = score 
    
    count += 1

# 3. การดึงข้อมูลออกมาโชว์ (ใช้ .items() เพื่อดึงออกมาทั้งคู่)
print("\n--- สรุปคะแนนทั้งหมดในระบบ ---")
for name, score in student_data.items():
    if score >= 50:
        status = "ผ่าน"
    else:
        status = "ตก"
    print(f"นักเรียน: {name} | คะแนน: {score} | สถานะ: {status}")