# Chapter 1 — The Python Data Model

This chapter introduces the Python Data Model: the protocols and special methods that allow custom objects to interact naturally with Python's built-in operations and language features.

The goal is to understand not only how to use Python syntax, but also how Python objects behave behind that syntax.

## Topics Covered

### 1. Object References and Identity

- Variable names as references to objects.
- Multiple names referencing the same object.
- Equality (`==`) versus identity (`is`).
- Mutable objects and shared references.

### 2. Classes and Instances

- Defining classes and creating instances.
- The `__init__` initializer.
- Instance attributes and methods.
- The role of `self`.

### 3. Class Attributes

- Defining attributes at class level.
- Accessing class attributes through instances.
- Instance attribute shadowing.
- Deleting an instance attribute and exposing the class attribute again.

### 4. Special Methods and Protocols

Special methods allow custom objects to support Python's built-in operations.

Examples explored:

| Special method | Purpose |
|---|---|
| `__len__` | Supports `len()` |
| `__getitem__` | Supports indexing and slicing |
| `__repr__` | Provides an official object representation |
| `__abs__` | Supports `abs()` |
| `__bool__` | Defines truth-value behavior |
| `__add__` | Supports `+` |
| `__mul__` | Supports `*` |

### 5. Named Tuples and Custom Sequences

Using `collections.namedtuple` to create lightweight record classes.

Implementing a `FrenchDeck` class with:

- A collection of card objects.
- `__len__` for deck size.
- `__getitem__` for indexing and slicing.
- Compatibility with iteration, `random.choice()`, and `sorted()`.

### 6. Operator Overloading: Vector

Implementing a two-dimensional `Vector` class.

The implementation explores:

- Vector initialization.
- Object representation.
- Vector magnitude using `math.hypot()`.
- Boolean evaluation.
- Vector addition.
- Scalar multiplication.

## Practical Examples

| File | Description |
|---|---|
| `examples/learnPyth.py` | Combined experiments covering the concepts explored in this chapter. |

## Learning Status

**In progress.**

Concepts are being explored through implementation, code execution, debugging, and explanation in my own words.

## Key Takeaway

Python's Data Model provides a common interface between user-defined classes and the Python language itself.

By implementing the appropriate special methods, custom objects can behave like native Python objects and participate in familiar operations.

## Reference

Luciano Ramalho, *Fluent Python: Clear, Concise, and Effective Programming*, 2nd Edition, O'Reilly Media.
