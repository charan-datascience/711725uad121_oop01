class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        return f"{self.name} earns {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        self.team_size = team_size
        super().__init__(name, salary)

    def describe(self):
        return super().describe() + f" and leads {self.team_size}"


print(Manager("Meena", 90000, 5).describe())
