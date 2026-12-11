import collections
from random import choice
import math

a = [1, 2, 3]
b = a

b.append(4)

print(a)
print(b)
print(a is b)


a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
print(a is b)


class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name} and I am {self.age}"


student = Student("Imene", 29)

print(student.name)
print(student.introduce())


print ("-----------------------------")

class Team:

    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)


team = Team(["Ali", "Sara", "Imene"])

print(len(team))

print ("-----------------------------")

class Book:

    category = "Programming"

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        return f"The book is titled {self.title}, and its author is {self.author}"


book1 = Book("Fluent Python", "Luciano Ramalho")
book2 = Book("Clean Code", "Robert Martin")

print(Book.describe(book1))
print(Book.describe(book2))

book1.category = "Software Engineering"
print(book1.category)

del book1.category

print(book1.category)

print("-----------------------------------")

Card =  collections.namedtuple('Card', ['rank', 'suit'])

class FrenchDeck:
    ranks = [str(n)for n in range(2, 11)] + list('JQKA')
    suits = 'spades diamonds clubs hearts'.split()

    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits
                                        for rank in self.ranks]

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, position):
        return self._cards[position]

beer_card = Card('7', 'diamonds')
print(beer_card)
print(beer_card.rank)
print(beer_card.suit)


deck = FrenchDeck()
print(len(deck))

deck1 = choice(deck)
print(deck1)
print(deck[:5])

suit_values = dict(spades=3, hearts=2, diamonds=1, clubs=0)

def spades_high(card):
    rank_value = FrenchDeck.ranks.index(card.rank)
    return rank_value * len(suit_values) + suit_values[card.suit]

for card in sorted(deck, key=spades_high):
    print(card)

print("--------------------------------------")

class Vector:

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __repr__(self):
        return f'Vector ({self.x!r}, {self.y!r})'

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __bool__(self):
        return bool(abs(self))

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Vector(x, y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    
    def __rmul__(self, scalar):
        return self * scalar
    
    def __bool__(self):
        return bool(self.x or self.y)
    

v1 = Vector(3, 4)
v2 = Vector(0, 0)

print(v1 + v2)

print(abs(v1))
print(bool(v1))
print(bool(v2))

print(v1 * 3)
print(3 * v1)
print(v1 + v2)