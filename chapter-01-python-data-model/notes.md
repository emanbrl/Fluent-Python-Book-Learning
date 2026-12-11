Chapter 1 --- The Python Data Model
Book: Fluent Python, 2nd edition --- Luciano Ramalho  
Purpose: A compact revision sheet for the concepts studied in
Chapter 1.
---
1. The central idea: the Python Data Model
The Python Data Model is the set of rules that explains how Python
objects work with the language.
It lets a custom object behave like a built-in object. For example, we
can make our own class work with:
`len(obj)`
`obj[index]`
`for item in obj`
`obj1 + obj2`
`abs(obj)`
`if obj:`
We do this by implementing special methods such as `__len__`,
`__getitem__`, `__add__`, and `__bool__`.
Key idea: Special methods connect our classes to Python's built-in
syntax and operations.
2. Special methods
Special methods are methods with names that begin and end with double
underscores, such as `__init__` and `__len__`.
Python calls them automatically in response to certain operations. We
usually do not call them directly.
Python operation   Special method
---
`len(obj)`         `obj.__len__()`
`repr(obj)`        `obj.__repr__()`
`str(obj)`         `obj.__str__()`
`bool(obj)`        `obj.__bool__()`; if absent, Python tries `__len__()`
`abs(obj)`         `obj.__abs__()`
`obj[index]`       `obj.__getitem__(index)`
`item in obj`      `obj.__contains__(item)` when implemented
`obj1 + obj2`      `obj1.__add__(obj2)`
`obj * number`     `obj.__mul__(number)`
`__init__` initializes a newly created instance. It is not the same as
creating the object itself; object creation is associated with
`__new__`.
Important naming detail
Use `__repr__`, not a similar-looking misspelling. A typo in a special
method name means Python will not recognize it as that special method.
3. Object identity and equality
Two variables can refer to the same object:
``` python
a = [1, 2, 3]
b = a
b.append(4)

print(a)       # [1, 2, 3, 4]
print(a is b)  # True
```
Here, `a` and `b` refer to one list.
Two separate objects can contain equal values:
``` python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)  # True: same contents
print(a is b)  # False: different objects
```
`==` asks whether values are equal.
`is` asks whether both references point to the exact same object.
4. Making a custom class behave naturally
`__len__`: support `len()`
``` python
class Team:
    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)

team = Team(["Ali", "Sara", "Imene"])
print(len(team))  # 3
```
`__getitem__`: support indexing and slicing
The `FrenchDeck` example stores cards in a list and delegates item
access to that list:
``` python
def __getitem__(self, position):
    return self._cards[position]
```
This allows:
``` python
deck[0]       # one card
deck[:5]      # first five cards
```
Because the class has `__getitem__` with integer indexing, Python can
also iterate over it using the sequence-style fallback, even though the
class does not define its own `__iter__`.
`FrenchDeck`: a sequence-like object
The deck example combines:
`collections.namedtuple` to represent each card with `rank` and
`suit`.
A list comprehension to build all cards.
`__len__` to make `len(deck)` work.
`__getitem__` to make indexing and slicing work.
As a result, the deck works with operations such as
`random.choice(deck)`, iteration, slicing, and `sorted()`.
Engineering lesson: Implementing a small set of expected methods can
make a custom class work with many existing Python features.
5. Class attributes and instance attributes
A class attribute belongs to the class and can be accessed through
instances. An instance attribute belongs to one particular object.
``` python
class Book:
    category = "Programming"  # class attribute

    def __init__(self, title):
        self.title = title    # instance attribute
```
If we assign `book.category = "Software Engineering"`, we create or
update an instance attribute that shadows the class attribute for that
instance.
If we then run `del book.category`, the instance attribute is removed.
Accessing `book.category` can reveal the class attribute again.
6. Operator overloading: making operators work with our objects
Operator overloading means defining how operators such as `+` and `*`
behave for a custom class.
For the `Vector` class:
``` python
def __add__(self, other):
    return Vector(self.x + other.x, self.y + other.y)

def __mul__(self, scalar):
    return Vector(self.x * scalar, self.y * scalar)
```
This allows:
``` python
v1 + v2
v1 * 3
```
The method returns a new `Vector`, rather than changing the original
vector.
Reflected operators: `__r...__`
A reflected method handles the operation when the custom object is on
the right side of the operator.
For example, `3 * vector` may require `Vector.__rmul__`, because the
left operand is an integer.
``` python
def __rmul__(self, scalar):
    return self * scalar
```
This reuses `__mul__` instead of duplicating its calculation.
Python first tries the normal operation and may try the reflected
operation if the first one cannot handle the operands.
Do not confuse: - `__mul__`: normal multiplication, such as
`vector * 3`. - `__rmul__`: reflected multiplication, such as
`3 * vector`. - `NotImplemented`: a special return value meaning that
this method does not handle the operation. It is not the same as the
`NotImplementedError` exception.
Augmented assignment
An expression such as `a += b` is augmented assignment: it combines an
operation with assignment. Special methods such as `__iadd__` can
support it. The chapter's overview introduces these methods; their
detailed behavior is covered later in the book.
7. The `Vector` example
The chapter's `Vector` class demonstrates how special methods let a
custom numeric type feel like a built-in type.
``` python
import math

class Vector:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __bool__(self):
        return bool(abs(self))

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
```
`__repr__` provides a useful representation, especially for
debugging.
`__abs__` returns the vector's magnitude.
`__bool__` makes a zero vector falsy and a nonzero vector truthy.
`__add__` defines vector addition.
`__mul__` defines multiplication by a scalar.
For a vector `(3, 4)`, `abs(vector)` is `5`.
8. Truth value testing: `__bool__` and `__len__`
Python accepts objects in Boolean contexts, such as `if`, `while`,
`and`, `or`, and `not`.
If a class defines `__bool__`, Python uses it.
Otherwise, Python tries `__len__`.
If `__len__` returns zero, the object is falsy; otherwise it is
truthy.
If neither method is defined, an instance of a user-defined class is
truthy by default.
The vector can define:
``` python
def __bool__(self):
    return bool(abs(self))
```
A shorter, faster alternative is:
``` python
def __bool__(self):
    return bool(self.x or self.y)
```
The second version avoids calculating the vector's magnitude. The
explicit `bool()` matters because `or` returns one of its operands, not
necessarily a Boolean.
9. Collection interfaces
The chapter gives an overview of important collection interfaces. An
interface describes the operations a type supports.
The `Collection` ABC brings together three basic interfaces:
Interface     What it supports               Main special method
---
`Iterable`    Iteration, such as `for`       `__iter__`
`Sized`       Getting the number of items    `__len__`
`Container`   Membership checks using `in`   `__contains__`
Important specializations:
`Sequence`: ordered collections such as `list` and `str`.
`Mapping`: key-value collections such as `dict`.
`Set`: collections such as `set` and `frozenset`.
Python does not require a class to inherit from these abstract base
classes to support the corresponding behavior. Implementing the relevant
methods may be enough.
A sequence is reversible because its items have an order. A dictionary
preserves key insertion order, but that does not mean its keys can be
rearranged freely.
For sets, `a & b` computes the intersection. The `Set` interface
supports this through `__and__`.
10. Why is `len()` a function, not a method?
We write `len(items)`, not `items.len()`.
The book explains that this design gives built-in objects efficient
access to their length. In CPython, the length of built-in collections
can be read directly from an internal C structure rather than by calling
a Python method.
Custom classes can still support `len()` by implementing `__len__`.
The book connects this design to two ideas from The Zen of Python:
"Practicality beats purity."
"Special cases aren't special enough to break the rules."
11. Other special-method families introduced in the chapter
The chapter's overview lists many special methods. You do not need
to memorize the full list now. Recognize the main families:
Representation: `__repr__`, `__str__`
Conversion and truth testing: `__bool__`, `__int__`, `__float__`
Collections: `__len__`, `__getitem__`, `__setitem__`,
`__contains__`
Iteration: `__iter__`, `__next__`, `__reversed__`
Object creation and initialization: `__new__`, `__init__`
Attribute access: `__getattr__`, `__setattr__`
Arithmetic and comparison: `__add__`, `__mul__`, `__eq__`, and
related methods
Reflected operators: methods such as `__radd__` and `__rmul__`
Augmented assignment: methods such as `__iadd__`
The book returns to many of these topics in later chapters.
12. Vocabulary from the chapter
---
Term                                Plain-English meaning
---
Data model / object model           The rules describing how objects
work with Python
Special method                      A specially named method Python
calls for an operation
Protocol                            An agreed set of methods that gives
an object a behavior
Interface                           The operations a type promises to
support
ABC (abstract base class)           A base class that describes an
interface
Operator overloading                Defining what an operator does for
your own class
Operand                             A value on either side of an
operator; in `a + b`, `a` and `b`
are operands
Reflected operator                  The corresponding operation handled
from the right-hand operand
Metaobject protocol                 The book's term for an API that
exposes and lets programmers
customize core language behavior
13. What to remember --- not what to memorize
Python syntax often works by calling special methods behind the
scenes.
A custom class can behave like a built-in type by implementing the
right methods.
`==` compares values; `is` checks object identity.
`__len__` supports `len()` and can also provide the fallback for
truth testing.
`__getitem__` can provide indexing, slicing, and sequence-style
iteration.
`__add__`, `__mul__`, and related methods define how operators work
with custom objects.
Reflected methods handle operations when the custom object is on the
right.
A protocol is about supported behavior; inheritance from an ABC is
not always required.
---
Self-test
Try answering without looking at the notes. If you cannot remember, look
it up, close the notes, and explain it again in your own words.
What is the Python Data Model trying to make possible?
What is the difference between `==` and `is`?
Which special method makes `len(my_object)` work?
Why can `FrenchDeck` be sliced and iterated over?
What is the difference between `__mul__` and `__rmul__`?
What happens when an object has `__len__` returning `0`, but no
`__bool__`?
What are the three interfaces combined by `Collection`?
Why does the book say `len()` is a function rather than a method?
What does a protocol describe?
Explain, in your own words, how special methods make a custom class
feel like a built-in Python type.
Chapter 1 status: Completed.  
Next: Chapter 2 --- An Array of Sequences.