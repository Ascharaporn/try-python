def launch_control(rank, code, override):
 return "ยิง" if(rank == "boom" and code == 101 or override == True)else "ห้ามยิง"
g = (input("กรุณากอรอกแรง์ของคุณ: ").lower())
u = int(input("กรุณาเลขรหัส: "))
n = (input("กรุณากรอกทางรหัสลัด: ")=="yes")
print(launch_control(g,u,n))


   
