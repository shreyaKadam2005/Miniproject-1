class Student:
    count=101 #static member of class student
    def accept(self):
        self.rollno = Student.count
#static member is accepted by class name
        Student.count+=1 
        self.name = input("enter a name of student:  ")
        self.marks1 = int(input("enter marks of 1st subject: "))
        self.marks2 = int(input("enter marks of 2nd subject: "))
        self.marks3 = int(input("enter marks of 3rd subject: "))

    def cal(self):
            self.total = self.marks1 + self.marks2 +self.marks3
            self.per =self.total/3

    def display(self):
            print("ROll No: ",self.rollno)
            print("Name: ",self.name)
            print("Marks of 1st subject: ",self.marks1)
            print("Marks of 2nd subject: ",self.marks2)
            print("Marks of 3rd subject: ",self.marks3)
            print("Total: ",self.total)
            print("Percentage: ",self.per)

class Studentmngsystem:
    stdlist={} #for making roll no as key
    def addstudent(self):
        s=Student()
        s.accept()
        s.cal()
        self.stdlist[s.rollno]=s
        print("student added with roll no successfully",s.rollno)

    def searchstudent(self):
        roll = int(input("enter a roll no to search: "))
        if roll in self.stdlist:
            s=self.stdlist[roll]
            s.display()
        else:
            print("student with roll no ",roll,"not found")

    def displayall(self):
        if self.stdlist:
            print("student details: ")
            for st in self.stdlist.values():
                st.display()
        else:
            print("no students to display")


def main():
    s1 = Studentmngsystem()
    while True:   #infinite loop
        print("========================student management system============================")
        print("1. Add student")
        print("2. Search student")
        print("3. Display all students")
        print("4. Exit")
        choice = int(input("enter your choice: "))
        match choice:
            case 1:
                s1.addstudent()
            case 2:
                s1.searchstudent()
            case 3:
                s1.displayall()
            case 4:
                print("exiting the program...")
                break
            case _:
                print("invalid choice, please try again")
main()