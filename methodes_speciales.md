# Python OOP Avancé

## Méthodes magiques, Décorateurs et Dataclasses

---

# Introduction

Depuis le début de la formation, nous utilisons déjà des méthodes magiques sans forcément le savoir.

Exemple :

```
hero = Hero("Arthur")
```

Lorsque nous créons un objet, Python appelle automatiquement une méthode spéciale.

Ces méthodes sont appelées :

* méthodes magiques
* méthodes spéciales
* dunder methods (Double UNDERscore)

Elles commencent et se terminent toujours par deux underscores.

Exemples :

```
__init__
__str__
__repr__
__eq__
```

---

# **init**

## Rôle

Le constructeur.

Il est exécuté automatiquement lorsqu'un objet est créé.

Exemple :

```
class Hero:

    def __init__(self, name):
        self.name = name
```

Création :

```
hero = Hero("Arthur")
```

Python exécute automatiquement :

```
hero.__init__("Arthur")
```

---

## Questions

Quand est appelé `__init__` ?

Réponse :

Lors de la création de l'objet.

---

Pourquoi utilise-t-on `__init__` ?

Réponse :

Pour initialiser les attributs de l'objet.

---

# **str**

## Rôle

Définir la représentation destinée aux humains.

Sans `__str__`

```
print(hero)
```

Affichage :

```
<__main__.Hero object at 0x001F4A2B>
```

Peu lisible.

---

Avec `__str__`

```
class Hero:

    def __str__(self):
        return f"{self.name} ({self.hp} HP)"
```

Affichage :

```
Arthur (100 HP)
```

---

## Quand Python utilise-t-il **str** ?

Lorsque nous faisons :

```
print(hero)
```

---

## Question

Pour qui est destiné `__str__` ?

Réponse :

Pour les utilisateurs.

---

# **repr**

## Rôle

Définir une représentation destinée aux développeurs.

L'objectif est d'afficher suffisamment d'informations pour comprendre rapidement l'état de l'objet.

Exemple :

```
class Hero:

    def __repr__(self):
        return f"Hero(name='{self.name}', hp={self.hp})"
```

---

Exemple :

```
heroes = [hero]

print(heroes)
```

Affichage :

```
[Hero(name='Arthur', hp=100)]
```

---

## Différence entre **str** et **repr**

### **str**

Affichage utilisateur.

Exemple :

```
Arthur (100 HP)
```

### **repr**

Affichage développeur.

Exemple :

```
Hero(name='Arthur', hp=100)
```

---

## Question

Pourquoi une liste affiche souvent `__repr__` ?

Réponse :

Parce que Python utilise la représentation développeur des objets contenus dans la collection.

---

# **eq**

## Rôle

Permet de définir comment deux objets sont comparés.

---

Sans `__eq__`

```
p1 = Person("Davit", 23)
p2 = Person("Davit", 23)

print(p1 == p2)
```

Résultat :

```
False
```

Pourquoi ?

Parce que Python compare les adresses mémoire.

---

Avec `__eq__`

```
def __eq__(self, other):
    return (
        self.name == other.name
        and self.age == other.age
    )
```

Résultat :

```
True
```

---

## Question

Que compare Python par défaut ?

Réponse :

L'adresse mémoire des objets.

---

# **gt**

## Rôle

Permet d'utiliser :

```
>
```

Exemple :

```
def __gt__(self, other):
    return self.age > other.age
```

Utilisation :

```
p1 > p2
```

---

# **lt**

## Rôle

Permet d'utiliser :

```
<
```

Exemple :

```
def __lt__(self, other):
    return self.age < other.age
```

Utilisation :

```
p1 < p2
```

---

# **len**

## Rôle

Permet d'utiliser :

```
len(obj)
```

Exemple :

```
class Inventory:

    def __len__(self):
        return len(self.items)
```

Utilisation :

```
len(inventory)
```

---

# **contains**

## Rôle

Permet d'utiliser :

```
item in collection
```

Exemple :

```
class Inventory:

    def __contains__(self, item):
        return item in self.items
```

Utilisation :

```
"sword" in inventory
```

---

# **getitem**

## Rôle

Permet d'utiliser :

```
inventory[0]
```

Exemple :

```
class Inventory:

    def __getitem__(self, index):
        return self.items[index]
```

---

# Tableau récapitulatif

| Méthode      | Utilisation         |
| ------------ | ------------------- |
| **init**     | Création d'objet    |
| **str**      | print(obj)          |
| **repr**     | Debug / collections |
| **eq**       | ==                  |
| **gt**       | >                   |
| **lt**       | <                   |
| **len**      | len(obj)            |
| **contains** | in                  |
| **getitem**  | obj[index]          |

---

# Les décorateurs

## Définition

Un décorateur est une fonction qui modifie le comportement d'une autre fonction ou d'une classe.

---

Exemple simple

```
@decorator
def hello():
    print("Hello")
```

Le symbole :

```
@
```

indique l'utilisation d'un décorateur.

---

# Le décorateur @property

C'est le décorateur le plus utilisé en programmation orientée objet.

---

Sans property

```
hero.get_hp()
```

---

Avec property

```
@property
def hp(self):
    return self._hp
```

Utilisation :

```
hero.hp
```

---

## Avantages

* Syntaxe plus propre
* Encapsulation
* Contrôle des accès

---

# Les setters

Un setter permet de contrôler les modifications.

Exemple :

```
@property
def hp(self):
    return self._hp

@hp.setter
def hp(self, value):
    self._hp = max(0, value)
```

---

Utilisation :

```
hero.hp -= 10
```

Le setter est automatiquement appelé.

---

## Pourquoi utiliser un setter ?

Validation des données.

Exemple :

Empêcher les HP négatifs.

---

# Dataclasses

## Problème

Certaines classes servent uniquement à stocker des données.

Exemple :

```
class Position:

    def __init__(self, x, y):
        self.x = x
        self.y = y
```

Beaucoup de code répétitif.

---

# Solution

```
from dataclasses import dataclass

@dataclass
class Position:
    x: int
    y: int
```

---

# Ce que génère automatiquement une dataclass

* **init**
* **repr**
* **eq**

---

# Exemple

```
p1 = Position(10, 20)

print(p1)
```

Résultat :

```
Position(x=10, y=20)
```

---

# Exemple de comparaison

```
p1 = Position(10, 20)
p2 = Position(10, 20)

print(p1 == p2)
```

Résultat :

```
True
```

---

## Comment la dataclass compare-t-elle les objets ?

Par défaut, tous les attributs déclarés dans la dataclass sont comparés.

Exemple :

```
@dataclass
class Person:
    name: str
    age: int
```

Équivalent à :

```
def __eq__(self, other):
    return (
        self.name == other.name
        and self.age == other.age
    )
```

---

# Quand utiliser une dataclass ?

Lorsque la classe contient principalement des données.

Exemples :

* Position
* Coordonnées GPS
* Adresse
* Configuration

---

# Quand éviter une dataclass ?

Lorsque la classe contient beaucoup de logique métier.

Exemples :

* Hero
* Monster
* BankAccount
* UserService

---
