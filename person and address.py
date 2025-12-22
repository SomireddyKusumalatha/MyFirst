class Address:
    def __init__(self,city,state,pincode):
        self.city=city
        self.state=state
        self.pincode=pincode
class Person:
    country="India"
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address

    def display_details(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("address:",self.address.city,self.address.state,self.address.pincode)

address=Address("Guntur","Andhra Pradesh",524301)
a=Person("kusuma",23,address)
a.display_details()
        
    
