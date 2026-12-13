grades = {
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

print("hello welcome to grader we help you get results fast and easy")

def valid(con):
    value = input(f"key your {con} results here: ")
    while not value.isdigit():
        value = input(f"key your {con} results here: ")
    """while value > 100:
            print("that is not true")
            value = input(f"key your {con} results here: ")
    while value < 0:
            print("that is not true")    
            value = input(f"key your {con} results here: ")"""

            

math = valid("maths")
eng = valid("english")
kiswa = valid("kiswa")
chem = valid("chem")
human = valid("geo/histo")
cre = valid("cre")
tech = valid("tech")

