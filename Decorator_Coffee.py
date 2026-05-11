from abc import ABC, abstractmethod


# 1. Component Interface
class Coffee(ABC):
    @abstractmethod
    def cost(self) -> float:
        pass

    @abstractmethod
    def description(self) -> str:
        pass


# 2. Concrete Component — the base coffee
class BasicCoffee(Coffee):
    def cost(self) -> float:
        return 2.00

    def description(self) -> str:
        return "Basic Coffee"


# 3. Base Decorator
class CoffeeDecorator(Coffee):
    def __init__(self, coffee: Coffee):
        self._coffee = coffee

    def cost(self) -> float:
        return self._coffee.cost()

    def description(self) -> str:
        return self._coffee.description()


# 4. Concrete Decorators — each adds to cost and description
class Milk(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 0.50

    def description(self) -> str:
        return self._coffee.description() + ", Milk"


class Sugar(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 0.25

    def description(self) -> str:
        return self._coffee.description() + ", Sugar"


class Vanilla(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 0.75

    def description(self) -> str:
        return self._coffee.description() + ", Vanilla"


class WhippedCream(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 1.00

    def description(self) -> str:
        return self._coffee.description() + ", Whipped Cream"


if __name__ == "__main__":
    # Order 1: Plain coffee
    order1 = BasicCoffee()
    print(f"Order: {order1.description()}")
    print(f"Total: ${order1.cost():.2f}\n")

    # Order 2: Coffee + Milk + Sugar
    order2 = BasicCoffee()
    order2 = Milk(order2)
    order2 = Sugar(order2)
    print(f"Order: {order2.description()}")
    print(f"Total: ${order2.cost():.2f}\n")

    # Order 3: Coffee + Milk + Vanilla + Whipped Cream
    order3 = BasicCoffee()
    order3 = Milk(order3)
    order3 = Vanilla(order3)
    order3 = WhippedCream(order3)
    print(f"Order: {order3.description()}")
    print(f"Total: ${order3.cost():.2f}")
