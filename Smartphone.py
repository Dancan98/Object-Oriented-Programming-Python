# Base class Smartphone
class Smartphone:
    def __init__(self, brand, model, storage_gb, battery_life):
        self.brand = brand
        self.model = model
        self.storage_gb = storage_gb
        self.__battery_life = battery_life  # Private attribute (encapsulation)

    def make_call(self, number):
        print(f"Calling {number} from {self.brand} {self.model}...")

    def check_battery(self):
        print(f"Battery life remaining: {self.__battery_life} hours")

    def use_battery(self, hours):
        # Simulate battery usage
        if hours <= self.__battery_life:
            self.__battery_life -= hours
        else:
            self.__battery_life = 0
        self.check_battery()

# Subclass GamingSmartphone inherits Smartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage_gb, battery_life, gpu_power):
        super().__init__(brand, model, storage_gb, battery_life)
        self.gpu_power = gpu_power

    # Polymorphism: override make_call to add extra feature
    def make_call(self, number):
        print(f"Launching game mode on {self.brand} {self.model} before calling.")
        super().make_call(number)

    def play_game(self, hours):
        print(f"Playing game with GPU power {self.gpu_power} for {hours} hours.")
        self.use_battery(hours)

# Example usage
phone = Smartphone("Apple", "iPhone 14", 128, 20)
phone.make_call("123-456-7890")
phone.use_battery(5)

gaming_phone = GamingSmartphone("ASUS", "ROG Phone 5", 256, 15, "Adreno 650")
gaming_phone.make_call("987-654-3210")
gaming_phone.play_game(3)
