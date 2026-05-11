# Decorator Design Pattern — Decorator_Coffee.py

---

## Program Description & Structure

This program is a Python implementation that demonstrates the Decorator pattern through a simple coffee ordering system. The idea is straightforward: instead of creating a separate class for every possible combination of a base object and its extras, you stack lightweight wrappers on top of each other — each one adding its own piece of behavior without changing what came before it.

The code is organized into a `Coffee` abstract base class, a `BasicCoffee` concrete class, a `CoffeeDecorator` base wrapper, and four concrete decorator classes — `Milk`, `Sugar`, `Vanilla`, and `WhippedCream`. A `__main__` block demonstrates three different orders of increasing complexity built entirely through stacking.

---

## The Decorator Pattern — What It Is and Where It's Applied

The Decorator pattern is built around one idea: adding responsibility to an object dynamically, without touching its class. Each decorator wraps an existing object, extends it slightly, and still looks exactly like the original from the outside — because it implements the same interface.

In this program, the `Coffee` abstract class defines the contract: every coffee, whether plain or fully loaded, must implement `cost()` and `description()`. `BasicCoffee` is the simplest possible fulfillment of that contract — a plain coffee with a base price and a simple description.

```python
class Coffee(ABC):
    @abstractmethod
    def cost(self) -> float: pass

    @abstractmethod
    def description(self) -> str: pass

class BasicCoffee(Coffee):
    def cost(self) -> float:
        return 2.00

    def description(self) -> str:
        return "Basic Coffee"
```

`CoffeeDecorator` is the base for all wrappers. It holds a reference to a `Coffee` object — which could be a `BasicCoffee` or another decorator — and delegates both methods to it by default. Concrete decorators inherit from this and override `cost()` and `description()` to add their own contribution on top of whatever the wrapped object already returns.

```python
class CoffeeDecorator(Coffee):
    def __init__(self, coffee: Coffee):
        self._coffee = coffee

class Milk(CoffeeDecorator):
    def cost(self) -> float:
        return self._coffee.cost() + 0.50

    def description(self) -> str:
        return self._coffee.description() + ", Milk"
```

Each decorator calls `self._coffee.cost()` and `self._coffee.description()` first, then adds its own values. This means the chain resolves from the inside out: the innermost object answers first, and each wrapper layer adds to the result before passing it along.

In `__main__`, three orders are assembled by wrapping:

```python
# Order 1: Plain
order1 = BasicCoffee()
# → "Basic Coffee" — $2.00

# Order 2: Coffee + Milk + Sugar
order2 = Sugar(Milk(BasicCoffee()))
# → "Basic Coffee, Milk, Sugar" — $2.75

# Order 3: Coffee + Milk + Vanilla + Whipped Cream
order3 = WhippedCream(Vanilla(Milk(BasicCoffee())))
# → "Basic Coffee, Milk, Vanilla, Whipped Cream" — $4.25
```

No new classes were needed. The combinations are built at runtime by stacking wrappers, and each one is still just a `Coffee` from the outside.

---

## Why Decorator? — Justification

The problem this pattern solves becomes obvious when you try to handle combinations without it. If you wanted to represent every possible coffee order through dedicated classes — `CoffeeWithMilk`, `CoffeeWithMilkAndSugar`, `CoffeeWithMilkAndVanillaAndWhippedCream` — the number of classes explodes combinatorially. Add one new ingredient and you'd need a new class for every existing combination that includes it. That approach is unmanageable almost immediately.

The Decorator pattern solves this by keeping the building blocks small and composable. Each ingredient is its own decorator, completely independent of the others. You combine them at runtime by wrapping, and the result is always a valid `Coffee` that correctly reports its total cost and full description. Adding a new ingredient tomorrow means adding one class — nothing else changes.

This pattern appears throughout real software wherever layered behavior is needed. Python's own standard library uses it: the `@property`, `@staticmethod`, and `@classmethod` decorators are all implementations of this same idea. Stream processing systems use it to wrap readers and writers with buffering, compression, or encryption. Web frameworks use it to wrap request handlers with authentication or logging middleware. Any time the right description is "take this thing and add something to it, without changing what it already does," the Decorator pattern is the right tool.

---

*Report prepared for the Software Architecture course.*
