def check_port(port_number):
 
 return "HTTP/HTTPS (Web Service)" if port_number == "443" or port_number == "80" else("SSH (Remote Management)" if port_number == "22" else"Other Service") 
network_db = {}
while True:
 print("กรุณากรอกเลขที่คุณสนใจได้แก่ เมนู 1 (เพิ่มข้อมูลพอร์ต),เมนู 2 (เช็ค IP รายเครื่อง),เมนู 3 (สรุปสถานะเน็ตเวิร์กทั้งหมด),เมนู 4 (ปิดระบบ): ")
 num = int(input("กรุณากรอกเลขที่เลือกแล้ว: "))

 if num == 1:
  ip_address = input("กรุณากรอกหมายเลขip address: ")
  port = int(input("กรุณากรอกหมายเลขพอร์ต: "))
  compilter = (check_port(port))
  network_db[ip_address] = compilter
  print(f"นี่คือเลขip{ip_address}นีคือเลขพอร์ต{port}")

 elif num == 2:
   check = input("กรุณากรอกไอพีที่คุณต้องการเช้ค: ")
   if check in network_db:
    print(f"IP: {check} | บริการ: {network_db[check]}")
   else:
    print("ไม่มีไอพีนี้")

 elif num == 3:
  if not network_db:
   print("ไม่พบรายนี้")
  else:
   for n,m in network_db.items():
    print(f"ชื่อไอพี{n}พอร์ตคือ{m}")

 else:
  print("ปิดระบบทไปเรียนเน้ตเวิร์กต่อ")
  break
  
    
  
