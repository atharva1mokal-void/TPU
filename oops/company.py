class Company:
    def get_company_name(self):
        print("In Parent class company")
        return 'Google'

class Employee(Company):
    def info(self):
        #calling the superclass methond using suoer() function
        c_name = super().get_company_name()
        print("Red works at", c_name)

emp = Employee()
emp.info()
emp.get_company_name()


