grades = {
    "A": 12,
    "A-": 11,
    "B+": 10,
    "B": 9,
    "B-": 8,
    "C+": 7,
    "C": 6,
    "C-": 5,
    "D+": 4,
    "D": 3,
    "D-": 2,
    "E": 1
}

langu = []
subject = []
total = 0

print("hello welcome to grader we help you get results fast and easy")

def valid(con):
    while True:
        value = input(f"key your {con} results here: ")
        if not value.isdigit() or len(value) > 2:
            print("Invalid input")
        else:
            value = int(value)
            if value > 100:
                print("Not true")
            else:
                subject.append(value)
                return value

def special(spec):
    while True:
        lan = input(f"key your {spec} results here: ")
        if not lan.isdigit() or len(lan) > 2:
            print("Invalid input")
        else:
            lan = int(lan)
            if lan > 100:
                print("Not true")
            else:
                return lan
      
def conversion(convert):
    if convert >= 80:
        pt = 12
    elif convert < 30:
        pt = 1
    else:
        pt = ((convert - 30) // 5) + 2           
    return pt
  

name = input("what is your name: ")
print()
math = valid("maths")
eng = special("english")
kiswa = special("kiwahili")
chem = valid("chem")
sci = valid("phy/bio")
human = valid("geo/histo")
cre = valid("cre")
tech = valid("tech")

if eng > kiswa:
    langu.append(kiswa)
    subject.append(eng)
else:
    langu.append(eng)
    subject.append(kiswa)
"""
subject.sort(reverse=True)
subject[:5]

for num in subject:
    total += num
total = total/700 * 100
points = ((total - 30) // 5) + 2"""

total_points = sum(conversion(m) for m in subject)
points = round(total_points / 7)


print(f"{name} here are your results for the test")
math = conversion(math)
eng = conversion(eng)
kiswa = conversion(kiswa)
chem = conversion(chem)
sci = conversion(sci)
human = conversion(human)
cre = conversion(cre)
tech = conversion(tech)

print(F"math  : {math}")
print(F"eng   : {eng}")
print(F"kiswa : {kiswa}")
print(F"chem  : {chem}")
print(F"sci   : {sci}")
print(F"human : {human}")
print(F"cre   : {cre}")
print(F"tech  : {tech}")

for key, values in grades.items():
    if points == values:
        print(f"you scored a {key:2}:{values:4}")
        print(f"your total is {total_points:.2f}")
