# Singleton Design Pattern — Logger.py

---

## Program Description & Structure

This program is a straightforward Python implementation built around one idea: demonstrating how the Singleton pattern works in practice. The entire implementation lives in a single file, `Logger.py`, which keeps it simple and easy to follow without any extra noise getting in the way.

The file includes a `Logger` class and a `__main__` block so it can be run and tested directly. The goal was never to build something complex — just enough to show the pattern clearly, nothing more.

---

## The Singleton Pattern — What It Is and Where It's Applied

The Singleton pattern is really about one thing: control. It makes sure that no matter how many times you try to get an instance of a class, you always get back the exact same object. Not a copy, not a new one — the same one.

In `Logger.py`, this is achieved through Python's `__new__` method, which is called before `__init__` every time someone writes `Logger()`. By intercepting object creation at that level, the class can check whether an instance already exists and return it instead of building a fresh one.

```python
class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._log = []
        return cls._instance
```

The `_instance` field is a class-level variable — it belongs to the class itself, not to any particular object. The first time `Logger()` is called, `_instance` is `None`, so a new object is created, stored, and returned. Every call after that finds `_instance` already set and returns it directly. The log list is initialized only once, at that first creation, so it persists across the entire program.

To prove it actually works, the `__main__` block grabs two references — `logger1` and `logger2` — both through the normal `Logger()` call. The check `logger1 is logger2` comes back `True`, confirming they point at the same object in memory. Then it logs three messages through `logger1` and reads them back through `logger2` — and all three are there. That's the pattern doing exactly what it's supposed to.

```python
logger1 = Logger()
logger2 = Logger()

if logger1 is logger2:
    print("Same instance: True")

logger1.log("Application started.")
logger1.log("User logged in.")
logger1.log("Data fetched successfully.")

print(f"Total logs recorded: {len(logger2.get_logs())}")
# Prints 3 — the same logs written through logger1
```

---

## Why Singleton? — Justification

The reason this pattern was chosen comes down to a very real problem: what happens when you need one shared resource across an entire program, but you can't guarantee that only one instance gets created?

Take the `Logger` as an example. If anyone could call `Logger()` freely and get a fresh object each time, different parts of the program would each hold their own private log list. One module logs startup events, another logs user actions — but they're writing into completely separate lists. When you go to review the logs, half of them are simply gone. The history is fragmented and unreliable.

The Singleton pattern solves this cleanly. By intercepting object creation through `__new__` and storing the single instance in a class variable, it becomes impossible to accidentally create a second logger. Every part of the program that asks for a `Logger` gets the same one, which means every message ends up in the same list, in order, with nothing lost.

It's a pattern that shows up constantly in real-world software — logging systems, configuration managers, database connection pools — anywhere you have something that genuinely needs to exist only once.

---

*Report prepared for the Software Architecture course.*
