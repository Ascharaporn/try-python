def calculate_bounty(rank, alive, multi):
 money = 1000000 if rank == "S" else(500000 if rank == "A" else 100000)
 money = money * 2 if (alive == True)else money
 total = money * multi
 return total
g = (input("กรุณากรอกแรงค์ของคุณ: ").upper())
u = (input("กรุณากรอกสถานะ: ")=="yes")
n = int("กรุณากรอกโบนัส: ")
print(calculate_bounty(g,u,n))
