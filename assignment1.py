# assignment1.py
# Part 1: Design Your Own Class (Superhero) — constructors, attributes, methods, encapsulation, inheritance
# Part 2: Polymorphism Challenge (Animals with move())

class Superhero:
    """
    A simple Superhero class:
    - constructor sets unique attributes
    - methods demonstrate behavior
    - private attribute (__secret_identity) demonstrates encapsulation
    """
    def __init__(self, hero_name, secret_identity, powers=None, health=100):
        self.hero_name = hero_name
        self.__secret_identity = secret_identity  # private / name-mangled
        self.powers = list(powers) if powers else []
        self.health = float(health)

    def use_power(self, power_name, target=None):
        """Use a power if the hero has it."""
        if power_name not in self.powers:
            print(f"{self.hero_name} doesn't have the power '{power_name}'.")
            return False
        msg = f"{self.hero_name} uses {power_name}"
        if target:
            msg += f" on {target}!"
        else:
            msg += "!"
        print(msg)
        return True

    def take_damage(self, amount):
        """Reduce health but never below 0."""
        self.health = max(self.health - amount, 0)
        print(f"{self.hero_name} takes {amount} damage. Health -> {self.health:.1f}")

    def heal(self, amount):
        """Increase health up to 100."""
        self.health = min(self.health + amount, 100)
        print(f"{self.hero_name} heals {amount}. Health -> {self.health:.1f}")

    @property
    def secret_identity(self):
        """Read-only masked access to the private identity (encapsulation example)."""
        s = self.__secret_identity
        if len(s) <= 2:
            return "*" * len(s)
        return s[0] + "*" * (len(s)-2) + s[-1]

    def reveal_identity(self, password):
        """Controlled (safe) access: only reveal when password matches."""
        # This simulates controlled access to a private attribute
        if password == "open-sesame":
            return self.__secret_identity
        return "Access denied."

    def __repr__(self):
        return f"Superhero({self.hero_name!r})"


class FlyingHero(Superhero):
    """
    Inherits from Superhero, adds flight-specific behavior and overrides use_power.
    Demonstrates inheritance + polymorphic override.
    """
    def __init__(self, hero_name, secret_identity, powers=None, health=100, flight_speed_kmh=600):
        super().__init__(hero_name, secret_identity, powers=powers, health=health)
        self.flight_speed_kmh = flight_speed_kmh

    def use_power(self, power_name, target=None):
        """Override: handle 'fly' specially, otherwise fallback to parent method."""
        if power_name == "fly":
            print(f"{self.hero_name} soars into the sky at {self.flight_speed_kmh} km/h!")
            return True
        return super().use_power(power_name, target)

    def fly_to(self, destination):
        print(f"{self.hero_name} flies to {destination} at {self.flight_speed_kmh} km/h.")


# -------------------------
# Part 2: Polymorphism Challenge
# -------------------------
class Animal:
    """Base class (interface) for animals. Defines move() that subclasses override."""
    def __init__(self, name):
        self.name = name

    def move(self):
        """Base method — meant to be overridden."""
        raise NotImplementedError("Subclasses must implement move()")


class Dog(Animal):
    def move(self):
        print(f"{self.name} runs on the ground. 🐕")


class Bird(Animal):
    def move(self):
        print(f"{self.name} flies in the sky. 🐦")


class Fish(Animal):
    def move(self):
        print(f"{self.name} swims through the water. 🐟")


# -------------------------
# Demonstration / Example usage
# -------------------------
if __name__ == "__main__":
    print("=== Part 1: Superhero (class, constructor, encapsulation, inheritance) ===")
    s = Superhero("Guardian", "John Doe", powers=["punch", "laser"], health=85)
    f = FlyingHero("Skybolt", "Jane Roe", powers=["punch", "fly", "shock"], health=90, flight_speed_kmh=900)

    print("\n-- Inspect objects --")
    print(s)           # uses __repr__
    print(f)           # FlyingHero instance

    print("\n-- Encapsulation demo --")
    print("Masked identity:", s.secret_identity)
    print("Reveal (wrong password):", s.reveal_identity("wrong"))
    print("Reveal (correct password):", s.reveal_identity("open-sesame"))

    print("\n-- Methods in action --")
    s.use_power("laser")
    s.use_power("invisibility")   # doesn't have it
    s.take_damage(30)
    s.heal(10)

    print("\n-- Inheritance & override --")
    f.use_power("fly")
    f.use_power("shock", "Evil Bot")
    f.fly_to("Sky City")

    print("\n\n=== Part 2: Polymorphism — animals with move() ===")
    animals = [Dog("Rex"), Bird("Tweety"), Fish("Nemo")]

    print("\n-- Calling move() directly on each instance --")
    for a in animals:
        a.move()

    print("\n-- Polymorphism via a function that accepts any Animal --")
    def let_move(creature: Animal):
        print("let_move ->", end=" ")
        creature.move()

    for a in animals:
        let_move(a)

    print("\n=== End of demo ===")
