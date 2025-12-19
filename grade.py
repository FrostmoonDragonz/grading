# Student 1
name = input("What's your name?")
def StudentAv(math_grade, science_grade, english_grade):
        
        math_grade = input("What is your math score?")
        science_grade = input("What is your science score?")
        english_grade = input("What is your english score?")
        average = (math_grade + science_grade + english_grade)/3
        if average >= 90:
         print(name + " got an A.")
        elif average>= 80:
            print(name + " got a B.")
        elif average >= 70:
            print(name + " got a C.")
        else:
         print(name + " needs improvement.")
        print("")

        StudentAv(average)