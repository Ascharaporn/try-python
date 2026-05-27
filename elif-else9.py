try:
 time = int(input("กรุณากรอกเวลา ณ ตอนนี้: "))
 if time >= 5 and time <= 11:
    status = "morning"
 elif time >= 12 and time <= 17:
    status = "afternoom"
 else:
    status = "night"

 print(f"good {status}, ringht now {time}")
except ValueError:
  print("กรุณาพิมพ์ใหม่")