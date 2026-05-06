score = int(input("Enter your score: "))

if score >= 70:
    print("A")
elif score >= 50:
    print("C")
elif score < 30:
    print("F")
else:
    print("Grade: Other")