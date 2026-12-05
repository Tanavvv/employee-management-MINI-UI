from employee import employee
from developer import developer
from manager import manager

employees=[
    employee(101,"john","jandoe@gmail.com"),
    developer(102,"jane","janedoe@gmail.com","python"),
    manager(103,"bob","bobdoe@gmail.com","python",10)
]
for employee in employees:
    print(employee.display_details())