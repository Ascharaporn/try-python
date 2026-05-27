def check_status(score):
  return "a" if score >=80 else("b" if score >=70 else ("c" if score >= 60 else "d"))
count = 0
results=[]
while count < 4:
 print(f"ลำดับที่{count+1}")
 name = input("กรุณากรอกชื่อ: ")
 number = int(input("กรุณากรอกคะแนน: "))
 if 0<= number <= 100:
  total = (check_status(number))
  print(f"ชื่อ{name}ได้คะแนน{number}เกรด{total}")
  results.append({"name": name, "score": number, "grade": total})
  count += 1
 else:
  print("เอาใหม่")
 for i in results:
  print(i)
 
  


