from dataclasses import dataclass, field


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Utilisé quand on fait print(person)
    # Affichage "lisible" pour un utilisateur
    def __str__(self):
        return f"{self.name}, {self.age} ans"

    # Utilisé surtout pour le debug, les listes, la console
    # Affichage plus utile pour un développeur, s'utilise quand on fait print([person])
    def __repr__(self):
        return f"Person(name='{self.name}', age={self.age})"

    # Définit quand deux objets sont considérés comme égaux (on peut mettre un check si pas bonne instance alors pas de comparaison)
    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented

        return self.name == other.name and self.age == other.age

    # Permet d'utiliser >
    def __gt__(self, other):
        if not isinstance(other, Person):
            return NotImplemented

        return self.age > other.age

    # Permet d'utiliser >=
    def __ge__(self, other):
        if not isinstance(other, Person):
            return NotImplemented

        return self.age >= other.age
    
    # Quand gt et ge sont implementés, python implemente automatiquement lt et le basé sur ça


class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    # Permet d'utiliser len(inventory)
    def __len__(self):
        return len(self.items)

    # Permet d'utiliser "sword" in inventory
    def __contains__(self, item):
        return item in self.items

    # Permet d'utiliser inventory[0]
    def __getitem__(self, index):
        return self.items[index]

    def __str__(self):
        return f"Inventaire : {self.items}"

    def __repr__(self):
        return f"Inventory(items={self.items})"


@dataclass
class Position:
    x: int
    y: int = field(compare=False) # -> Ici ça permet de dire à python que l'attribut y ne doit pas être pris en comtpe lors du test d'egalité avec __eq__

    # Dataclass génère déjà __init__, __repr__ et __eq__ (__eq__ est basé de base sur tout les attributs)
    # Ici on redéfinit seulement __str__ pour un affichage plus lisible
    def __str__(self):
        return f"Position x={self.x}, y={self.y}"


# -----------------------
# Tests / démonstrations
# -----------------------

p1 = Person("Davit", 23)
p2 = Person("Khun", 30)
p3 = Person("Davit", 23)

print(p1)
print([p1])

print(p1 == p3)
print(p2 > p1)


inventory = Inventory()
inventory.add_item("sword")
inventory.add_item("shield")
inventory.add_item("potion")

print(inventory)
print(len(inventory))
print("sword" in inventory)
print(inventory[0])


pos1 = Position(6, 5)
pos2 = Position(6, 99)

print(pos1)
print([pos1])
print(pos1 == pos2)
