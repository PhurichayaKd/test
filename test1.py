def Num(Score):

    if Score >= 90:
        print("เกรดที่ได้ คือ A")
    elif Score >= 80:
        print("เกรดที่ได้ คือ B")
    elif Score >= 70:
        print("เกรดที่ได้ คือ C")
    elif Score >= 60:
        print("เกรดที่ได้ คือ D")
    else:
        print("เกรดที่ได้ คือ F")

print("Enter your score: ")
Score = int(input())
Num(Score)