# Mini Project: Employee Management System
# Phase 1 — Employee
# Create an Employee class.
# Every employee should have:
# - Employee ID
# - Name
# - Age
# - Department
# - Salary
# Create 3 employees with different information.
# For now, just create the class and objects and display their details.
# Don't add menu, class variables, static methods, private variables, etc. yet.
# We'll build those one feature at a time.

# 🚀 Phase 2 — Add an Instance Method




employee_id = []

employee = []

class Emoplyee :

    total_employee = 0


    def __init__(self,e_id,n,a,dpt,s):

        if Emoplyee.is_valid_department(dpt) and Emoplyee.is_valid_salary(s) and Emoplyee.is_valid_employee_id(e_id):

            self.employee_ID = e_id
            self.name = n
            self.age = a
            self.department = dpt
            self.__salary = s
            Emoplyee.total_employee += 1
            employee_id.append(e_id)
            employee.append(self)

        else:
            print("Invalid Department  or  Invalid Salary  or  Invalid Employee ID")
    
    #            TO SHOW DETAILS                      
    
    def show_details (self):

        print(self.employee_ID)
        print(self.name)
        print(self.age)
        print(self.department)
        print(self.__salary)
        print("-----------------------")

    
    #           TO SHOW THE EMOPLOYEE TOTAL COUNT        
    
    @classmethod

    def show_total_employee (cls):

        print(f"total employe count : {cls.total_employee}")
    
    #            DEPARTMENT VALIDATION                    

    @staticmethod

    def is_valid_department(department):

        if department in valid_department:
            return True
        else:
            return False
    
    #                 SALARY VALIDATION                     

    @staticmethod

    def is_valid_salary(salary):

        if salary > 0:
            return True
        else:
            return False
    
    #                EMPLOYEE ID VALIDATION
    
    @staticmethod

    def is_valid_employee_id (employee_ID):

        if employee_ID not in employee_id :
            return True
        elif employee_ID in employee_id:
            return False

    #                 TO UPDATE THE SALARY 
    
    def update_salary(self,new_salary):

        if Emoplyee.is_valid_salary(new_salary):
            self.__salary = new_salary
    
    #                 TO GET THE UPDATED SALARY / UPDATED NAME / UPDATED AGE / UPDATED DEPARTMENT
    
    def get_salary (self):

        print(f"Salary : {self.__salary}")

    def update_name (self,new_name):

        self.name = new_name

    def update_age (self,new_age):

        self.age = new_age

    def update_department(self,new_dpt):
        if Emoplyee.is_valid_department(new_dpt):
            self.department = new_dpt
    
    #              TO FIND THE EMPLOYEEE
    
    def find_employee (self,emp_id):
        
        found = False

        for emp in employee: 

            if emp.employee_ID == emp_id:
                emp.show_details()
                found = True

        if found == False:
            print("Employee ID not found")

    #            TO REMOVE THE EMPLOYEE
    
    def remove_employee (self,emp_id):

        found = False

        for emp in employee:

            if emp.employee_ID == emp_id:
                employee.remove(emp)
                employee_id.remove(emp_id)
                Emoplyee.total_employee -= 1
                found = True
        
        if found == False :
            print("Employee ID not found")
    


valid_department = ["IT", "HR", "Finance", "Marketing"]

e1 = Emoplyee(1001,"Sneha Dixit",22,"HR",50000)
e2 = Emoplyee(1002,"VijayKumar Bura",23,"IT",45000)
e3 = Emoplyee(1003,"Kiran Kamble",25,"Finance",40000)



# 1. Show employee details
print("===== EMPLOYEE DETAILS =====")
e1.show_details()
e2.show_details()
e3.show_details()


# 2. Show total employees
print("===== TOTAL EMPLOYEES =====")
Emoplyee.show_total_employee()


# 3. Check department validation
print("===== DEPARTMENT VALIDATION =====")
print(Emoplyee.is_valid_department("IT"))
print(Emoplyee.is_valid_department("Sales"))


# 4. Check salary validation
print("===== SALARY VALIDATION =====")
print(Emoplyee.is_valid_salary(50000))
print(Emoplyee.is_valid_salary(-5000))


# 5. Check Employee ID validation
print("===== EMPLOYEE ID VALIDATION =====")
print(Emoplyee.is_valid_employee_id(1001))
print(Emoplyee.is_valid_employee_id(1004))


# 6. Get current salary
print("===== CURRENT SALARY =====")
e1.get_salary()


# 7. Update salary
print("===== UPDATE SALARY =====")
e1.update_salary(60000)

# Check updated salary
e1.get_salary()

# Find the employee
print("===== FIND EMPLOYEE =====")

e1.find_employee(1002)
e1.find_employee(9999)

# Remove the employee
print("===== REMOVE EMPLOYEE =====")
e1.remove_employee(1003)
Emoplyee.show_total_employee()
e1.remove_employee(9999)