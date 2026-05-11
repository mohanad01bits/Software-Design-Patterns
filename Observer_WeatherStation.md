# Observer Design Pattern — Observer_WeatherStation.py

---

## Program Description & Structure

This program is a Python implementation that demonstrates the Observer pattern through a simple weather station system. The idea is straightforward: when something changes in one place, every other part of the program that cares about that change gets notified automatically — without the thing that changed needing to know anything about who's listening.

The code is organized into abstract base classes for `Observer` and `Subject`, a concrete `WeatherStation` class that acts as the source of events, and three concrete observer classes that each react differently to those events. A `__main__` block ties everything together and shows the pattern working live, including what happens when an observer unsubscribes mid-run.

---

## The Observer Pattern — What It Is and Where It's Applied

The Observer pattern is built around one idea: separating the thing that produces events from the things that react to them. The subject doesn't know — and doesn't care — who is listening. It just announces what happened, and whoever is subscribed handles it their own way.

In this program, the `Observer` abstract class defines the contract: any observer must implement an `update()` method that receives the event name and the new data. The `Subject` abstract class defines the other side: any subject must support `subscribe()`, `unsubscribe()`, and `notify()`.

```python
class Observer(ABC):
    @abstractmethod
    def update(self, event: str, data):
        pass

class Subject(ABC):
    @abstractmethod
    def subscribe(self, observer: Observer): pass

    @abstractmethod
    def unsubscribe(self, observer: Observer): pass

    @abstractmethod
    def notify(self, event: str, data): pass
```

The `WeatherStation` class is the concrete subject. It holds an internal list of subscribed observers and a current temperature value. When `set_temperature()` is called, it updates the value and immediately calls `notify()`, which loops through every subscribed observer and calls their `update()` method.

```python
def set_temperature(self, temp: float):
    self._temperature = temp
    self.notify("temperature_change", temp)

def notify(self, event: str, data):
    for observer in self._observers:
        observer.update(event, data)
```

Three concrete observers each respond differently:

- `PhoneDisplay` simply prints the new temperature to a mobile-style output.
- `WebDashboard` prints it in a dashboard-style format.
- `AlertSystem` checks the value against a threshold and prints a warning if it's exceeded.

```python
class AlertSystem(Observer):
    def __init__(self, threshold: float):
        self._threshold = threshold

    def update(self, event: str, data):
        if data >= self._threshold:
            print(f"[ALERT SYSTEM] ⚠ High temp warning! {data}°C exceeds {self._threshold}°C")
        else:
            print(f"[Alert System] Temperature {data}°C is within safe range.")
```

In `__main__`, all three observers are subscribed, two temperature readings are pushed, then `PhoneDisplay` is unsubscribed and a third reading is pushed — confirming that only the remaining two observers receive it.

```python
station.subscribe(phone)
station.subscribe(web)
station.subscribe(alerts)

station.set_temperature(22.5)   # All three notified
station.set_temperature(38.0)   # All three notified, alert fires

station.unsubscribe(phone)

station.set_temperature(19.0)   # Only web and alerts notified
```

---

## Why Observer? — Justification

The problem this pattern solves becomes clear when you imagine the alternative. Without it, the `WeatherStation` would have to know exactly which displays and systems exist, call each one manually, and be updated every time a new subscriber is added or removed. The station and its consumers would be tightly coupled — a change in one would ripple into the other.

The Observer pattern breaks that coupling entirely. The station knows nothing about its subscribers except that they implement `update()`. New observers can be added without touching the station at all. Old ones can be removed at runtime. Each observer handles its own logic independently — the display just shows, the alert system just checks, and neither interferes with the other.

This pattern appears throughout real software: UI frameworks use it to keep views in sync with data models, message brokers use it to distribute events to subscribers, and operating systems use it to dispatch input events to registered handlers. Anywhere that "something happened, and multiple things need to know" is the right description of the problem, the Observer pattern is the right solution.

---

*Report prepared for the Software Architecture course.*
