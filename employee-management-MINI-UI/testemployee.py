from employee import employee
from developer import developer
from manager import manager
employee1 = employee(101,"john","jandoe@gmail.com")
employee2 = employee(102,"pon","pon@gmail.com")
employee3 = employee(103,"shon","shon@gmail.com")
developer=developer(201,"sanu","sanu@gmail.com","python")
manager=manager(301,"laanu","laanu@gmail.com","python",5)
print(manager.display_details())
print(developer.display_details())
print(employee1.display_details())
print(employee2.display_details())
print(employee3.display_details())