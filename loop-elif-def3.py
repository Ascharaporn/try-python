def classify_studen(score):
    if score >= 50:
        return "Passed"
    else:
        return "Failed"
list1 = []
list2 = []
try:
 
 count = 0
 while count < 3:
    print(f"ลำดับที่{count+1}")
    
    name = input("กรุณากรอกชื่อ: ")
    scores = int(input("กรุณากรอกคะแนน: "))
    result = classify_studen(scores)
    print(f"นาม{name}คะแนนที่ได้{result}")
    


    if result == "Passed":
     list1.append(name)
    else:
     list2.append(name)
    count += 1

 print("--- คนที่สอบผ่าน ---")
 for n in list1:
    print(n)
 print("--- คนที่สอบตก ---")
 for n in list2:
    print(n)

except ValueError:
 print("กรุณาดำเนินการอีกรอบ")
  #ติว
   
    