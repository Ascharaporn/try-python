try:
    def count(age,money):
      return "pass" if (age >= 18 and money >= 1000 )else "not pass".lower()
    ages = int(input("กรุณากรอกอายุของคุณ: "))
    monays = int(input("กรุณากรอกงเินของคุณ: "))
    print((count(ages,monays)))
except ValueError:
    print("กรุณากรอกใหม่อีกรอบ")