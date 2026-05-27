score = int(input("กรุณากรอกคะแนนค่ะ: "))
if score >= 80:
    ga = "A"
elif score >= 70:
    ga = "B"
elif score >= 60:
    ga = "C"
elif score >= 50:
    ga = "D"
else:
    ga = "F"
print(f"เกรดคุณคือ{ga}")