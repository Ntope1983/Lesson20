class Person:
    def __init__(self, name, salary, sum_serves=0):
        self.name = name
        self.salary = salary
        self.sum_serves = sum_serves


class Waiter(Person):
    def serve(self, costumers, barista):
        print(f"Waiter: {self.name} serve {costumers} using barista {barista.name}")
        self.sum_serves += costumers
        barista.prepare(costumers)

    def __str__(self):
        return f"O Waiter: {self.name} εξυπηρέτησε {self.sum_serves}"


class Barista(Person):
    def prepare(self, costumers):
        print(f"Barista: {self.name} prepare {costumers}")
        self.sum_serves += costumers

    def __str__(self):
        return f"O Barista: {self.name} εξυπηρετησε {self.sum_serves}"
