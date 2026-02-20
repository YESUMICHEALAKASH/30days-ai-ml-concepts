'''
*
**
***
****
*****

for i in range(1,6):
    print("*"*i)'''


class clg:
    def __init__(self, name, age, clg, dept):
        self.name = name
        self.age = age
        self.clg = clg
        self.dept = dept

    def display(self):
        print(f"""Student Information:
Name: {self.name}
Age: {self.age}
College: {self.clg}
Department: {self.dept}
""")

s1 = clg('Akash', 20, 'PET Engineering College', 'Computer Science')

s1.display()   
