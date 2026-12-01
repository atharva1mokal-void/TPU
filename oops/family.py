class Mother:
    def Mother_info(self):
        print("Mother")

class Father(Mother):
    def Father_info(self):
        print("Mother to Father")

class Child(Father):
    def Child_info(self):
        print("From Father to child")

ch_ild = Child()

ch_ild.Mother_info()
ch_ild.Father_info()
ch_ild.Child_info()