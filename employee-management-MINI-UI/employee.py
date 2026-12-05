class employee:
    def __init__(self, emp_id, name, email):
        self.emp_id = emp_id
        self.name = name
        self.email = email

    def display_details(self):
        return {"id": self.emp_id, "name": self.name, "email": self.email}
        