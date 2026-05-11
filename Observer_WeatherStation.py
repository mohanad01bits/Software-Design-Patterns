from abc import ABC, abstractmethod


# 1. Observer Interface
class Observer(ABC):
    @abstractmethod
    def update(self, event: str, data):
        pass


# 2. Subject (Observable) Interface
class Subject(ABC):
    @abstractmethod
    def subscribe(self, observer: Observer):
        pass

    @abstractmethod
    def unsubscribe(self, observer: Observer):
        pass

    @abstractmethod
    def notify(self, event: str, data):
        pass


# 3. Concrete Subject — WeatherStation
class WeatherStation(Subject):
    def __init__(self):
        self._observers: list[Observer] = []
        self._temperature = None

    def subscribe(self, observer: Observer):
        self._observers.append(observer)

    def unsubscribe(self, observer: Observer):
        self._observers.remove(observer)

    def notify(self, event: str, data):
        for observer in self._observers:
            observer.update(event, data)

    def set_temperature(self, temp: float):
        self._temperature = temp
        self.notify("temperature_change", temp)


# 4. Concrete Observers
class PhoneDisplay(Observer):
    def update(self, event: str, data):
        print(f"[Phone Display]    Temperature updated → {data}°C")


class WebDashboard(Observer):
    def update(self, event: str, data):
        print(f"[Web Dashboard]    New reading received → {data}°C")


class AlertSystem(Observer):
    def __init__(self, threshold: float):
        self._threshold = threshold

    def update(self, event: str, data):
        if data >= self._threshold:
            print(f"[ALERT SYSTEM]     ⚠ High temp warning! {data}°C exceeds {self._threshold}°C")
        else:
            print(f"[Alert System]     Temperature {data}°C is within safe range.")


if __name__ == "__main__":
    # Create the subject
    station = WeatherStation()

    # Create observers
    phone   = PhoneDisplay()
    web     = WebDashboard()
    alerts  = AlertSystem(threshold=35.0)

    # Subscribe all observers
    station.subscribe(phone)
    station.subscribe(web)
    station.subscribe(alerts)

    print("=== Reading 1: Normal temperature ===")
    station.set_temperature(22.5)

    print("\n=== Reading 2: High temperature ===")
    station.set_temperature(38.0)

    # Unsubscribe the phone display
    print("\n[Phone Display unsubscribed]\n")
    station.unsubscribe(phone)

    print("=== Reading 3: After unsubscribe ===")
    station.set_temperature(19.0)
