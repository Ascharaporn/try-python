def evaluate_weapon(damage):
    return "S-Rank" if damage >= 80 else("A-Rank" if damage >= 50 else "B-Rank")
armory_dict = {}
dose = 0
while dose < 3:
    print(f"number{dose+1}")
    weapon = input("กรุณากรอกอาวุธ: ")
    number = int(input("กรุณากรอกลำดับ: "))
    so = (evaluate_weapon(number))
    armory_dict[weapon] = so
    dose += 1
print("\n--- สรุป (แบบ Dictionary) ---")
for w,r in armory_dict.items():
    secret_tag = " [อาวุธลับ]" if r == "S-Rank" else ""
    print(f"อาวุธ: {w} | ระดับ: {r}{secret_tag}")


    