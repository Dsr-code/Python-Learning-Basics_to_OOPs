# 🐍 Devdeep's Python Learning Journey

> **Goal:** ML / AI Analyst or Engineer  
> **Daily Time:** 4 hours (1.5 hrs learning + 2.5 hrs coding)  
> **Approach:** Learn → Close tutorial → Build from scratch → Move forward only when checkpoint is done

---

## 📍 Overall Roadmap

| Stage | Topic | Status |
|-------|-------|--------|
| Stage 1 | Python Basics | ✅ Complete |
| Stage 2 | Control Flow | ✅ Complete |
| Stage 3 | Data Structures | ✅ Complete |
| Stage 4 | Functions | ✅ Complete |
| Stage 5 | File Handling | ✅ Complete |
| Stage 6 | Error Handling | ✅ Complete |
| Stage 7 | OOP (Sub-Stages 1–4) | 🔄 In Progress |
| Stage 8 | Modules & Libraries | ⏳ Upcoming |
| Stage 9 | Intermediate Python | ⏳ Upcoming |
| Stage 10 | NumPy / Pandas / Matplotlib | ⏳ Upcoming |

---

## Stage 1 — Python Basics
**Topics:** Variables, Data Types, Input/Output, Operators, String operations, Type conversion  
**Checkpoint:** Basic calculator + mad-libs game from scratch

---

## Stage 2 — Control Flow
**Topics:** if/elif/else, for loops, while loops, break/continue/pass, Nested loops  
**Checkpoint:** Number guessing game with limited attempts and score tracker

---

## Stage 3 — Data Structures

### 🔤 Strings
**Topics:** Slicing, methods, formatting, string operations

**10 Practice Questions:**
1. Reverse a string without using `[::-1]`
2. Check if a string is a palindrome
3. Count vowels in a string
4. Remove all spaces without `.replace()`
5. Capitalize first letter of every word without `.title()`
6. Find the most frequent character
7. Check if two strings are anagrams
8. Reverse each word separately — `'hello world'` → `'olleh dlrow'`
9. Remove duplicate characters maintaining order
10. Compress a string — `'aaabbc'` → `'a3b2c1'`

---

### 📋 Lists
**Topics:** Indexing, slicing, methods, nested lists, list comprehension

**10 Practice Questions:**
1. Print 3rd element and last element without hardcoding index
2. Add element to end, add to middle, delete first element
3. Sort `[5,3,8,1,9,2]` ascending and descending
4. Print only even numbers from `[1..10]` using loop only
5. Take 5 inputs, find average and max
6. Count frequency of each item — no `set()` or `Counter()`
7. Reverse a list — no `reverse()`, no `[::-1]`
8. Merge `[1,2,3]` and `[4,5,6]` in alternate order → `[1,4,2,5,3,6]`
9. Flatten `[[1,2],[3,4],[5,6]]` → `[1,2,3,4,5,6]`
10. Remove duplicates from `[3,1,4,1,5,9,2,6,5,3]` and sort — no `set()`, no `sorted()`

**Key Discoveries:**
- `break` to stop loop early when condition is met
- Store list length before loop when dynamically modifying list
- List comprehension: `[j for i in nested for j in i]`
- `+` operator on lists merges them

---

### 📦 Tuples
**Topics:** Immutability, indexing, count, slicing, type casting

**10 Practice Questions:**
1. Print 3rd and last element of `(10,20,30,40,50)`
2. Count occurrences of `2` in `(1,2,3,2,4,2,5)` — no loop
3. Find index of `'banana'` — no loop
4. Find max and min of `(5,3,8,1,9,2)` — no sorting
5. Merge two tuples without converting to list
6. Reverse tuple without converting to list
7. Get only even numbers as new tuple — no list
8. Sum all elements of nested tuple `((1,2),(3,4),(5,6))`
9. Remove duplicates — no `set()`
10. Sort students by marks descending — result as tuple

**Key Discoveries:**
- `()` creates a generator, NOT a tuple — use `tuple()` explicitly
- `set()` removes duplicates but loses order — use list + loop to maintain order
- Slicing `[::-1]` works directly on tuples and returns a new tuple

---

### 📚 Dictionaries
**Topics:** Key-value pairs, `.get()`, `.update()`, `.items()`, `.pop()`

**10 Practice Questions:**
1. Create student dict, print only marks
2. Add new key and update existing key — show 2 different ways
3. Access non-existent key using `[]` vs `.get()` — compare behavior
4. Loop and print all names and marks using `.items()`
5. Find student with highest marks — no `max()`
6. Count word frequency from a list — store in dict
7. Merge two dicts — d2 values win on conflict
8. Extract keys list and values list — no `.keys()` or `.values()`
9. Sort by marks descending — result as dict
10. Count word frequency from a paragraph string

**Key Discoveries:**
- `[]` raises `KeyError` if key missing — `.get()` returns `None`
- Cannot delete from dict while looping over it — use `range(total)` pattern
- `.update()` adds new keys AND updates existing ones in one call

---

### 🔵 Sets
**Topics:** Uniqueness, union, intersection, difference, symmetric difference

**10 Practice Questions:**
1. Add and remove elements from a set
2. Remove duplicates from list in one line using `set()`
3. Create empty set — why can't you use `{}`?
4. Find union, intersection, difference of two sets
5. Find symmetric difference — explain in own words
6. Check if subset — no `issubset()`, use loop
7. Find duplicate names from a list using sets
8. Check if disjoint — no `isdisjoint()`
9. Find common elements of three sets
10. Find unique words and count from a paragraph

**Key Discoveries:**
- `{}` creates empty dict, NOT set — always use `set()`
- Sets are unordered — order not guaranteed on print
- Two-set approach for finding duplicates: `seen` set + `duplicates` set

---

## Stage 4 — Functions
**Topics:** def, parameters, return, default args, `*args`, `**kwargs`, scope, lambda, recursion

**10 Practice Questions:**
1. `greet(name)` — print hello message
2. `add(a, b)` — return sum, not print
3. `calculator(a, b, op)` — handle all 4 operators + invalid input
4. `greet(name='Stranger')` — default argument
5. `*args` function — sum any number of arguments
6. `**kwargs` function — print all key-value pairs
7. `is_prime(n)` — return True/False
8. Lambda to sort list of tuples by marks descending
9. Recursion — `factorial(5)` = 120
10. Recursion — first 10 Fibonacci numbers

**Key Discoveries:**
- `return` sends value to caller — `print` only displays
- `*args` = tuple inside function, `**kwargs` = dict inside function
- Lambda: `lambda x: x[1]` replaces a full function definition
- Recursion always needs a base case — without it = infinite loop
- `global` keyword lets you modify outer variable from inside function

---

## Stage 5 — File Handling
**Topics:** open(), read/write/append, with statement, file modes, CSV, seek(), flush()

**10 Practice Questions:**
1. Create and write to `hello.txt` using `with open`
2. Read and print file contents
3. Append to file without overwriting
4. Write numbers 1–10 each on new line
5. Read file and sum all numbers
6. Find student with highest marks from file
7. User input loop — save to file until 'quit'
8. Create and read CSV using `csv` module
9. Diary app — add/view/quit using `seek()` and `flush()`
10. Merge two files — remove duplicate lines

**Key Discoveries:**
- `print(value, file=f)` auto-adds newline — no need for `\n`
- `r+` mode allows read + write but pointer moves on write — use `seek(0)` to reset
- `flush()` forces buffer to write to disk before reading back
- `eval()` converts string to Python expression — dangerous with user input
- `csv.reader()` returns each row as a list automatically

---

## Stage 6 — Error Handling
**Topics:** try/except, specific exceptions, finally, raise, `except Exception as e`

**5 Practice Questions:**
1. Handle `ZeroDivisionError` — don't crash on division by zero
2. Handle `ValueError` — graceful message if string given instead of number
3. Handle `FileNotFoundError` + `finally` block
4. Handle `IndexError` on list access
5. Custom error with `raise ValueError` — handle outside with try/except

**Key Discoveries:**
- Always use specific exceptions — never bare `except:`
- `finally` runs whether error occurs or not — good for cleanup
- `except Exception as e` — `e` stores the error message
- `raise` creates custom errors — useful for input validation

---

## Stage 7 — OOP

### Sub-Stage 1 — Classes, Objects, Constructor ✅
**Topics:** class, object, `__init__`, instance variables, class variables, `dir()`, `help()`, `__dict__`

**Key Concepts:**
- Class = Blueprint, Object = Instance made from blueprint
- Class variables shared across all objects — instance variables unique per object
- `Employee.noOfEmployee` to modify class variable inside method
- `object.__dict__` shows instance variables, `Class.__dict__` shows class level

**Projects built:** Dog, BankAccount, Circle, Library, Employee, Cart, Student (topper finder)

---

### Sub-Stage 2 — Methods & Access Modifiers ✅
**Topics:** `@classmethod`, `@staticmethod`, public/protected/private, name mangling

**Key Concepts:**
- `public` — `self.name` — accessible anywhere
- `protected` — `self._name` — convention only, accessible but not recommended
- `private` — `self.__name` — name mangling: `_ClassName__varName`
- `@classmethod` takes `cls` — changes class level attributes
- `@staticmethod` — no `self`, no `cls` — just a utility function in the class
- `@classmethod` as alternative constructor — `fromString("Ali-95")`

---

### Sub-Stage 3 — Magic/Dunder Methods ✅
**Topics:** `__str__`, `__repr__`, `__len__`, `__add__`, `__mul__`, `__del__`

**Key Concepts:**
- Magic methods invoked automatically by Python — no manual call needed
- `__str__` → human readable, `__repr__` → developer/debug format
- `__add__` enables `+` operator on objects (Operator Overloading)
- `__del__` called when object reference count reaches 0
- Operator Overloading ≠ Method Overloading (Python doesn't support method overloading natively)

---

### Sub-Stage 4 — Inheritance & super() ✅
**Topics:** Single, Multilevel inheritance, method overriding, `super()`

**Key Concepts:**
- Child class inherits all methods and attributes of parent
- `super().__init__()` — call parent constructor from child
- `super().method()` — call parent method from overridden child method
- Method Overriding — child redefines parent's method
- Multilevel: `A → B → C` — chain of inheritance
- Don't give method and attribute the same name — causes conflict

---

## 💡 Golden Rules Learned Along the Way

```
1. Close the tutorial — open a blank file — build from scratch
2. Struggle for 45 mins before asking for help — it sticks better
3. When stuck on a loop modifying a list — store len() before the loop
4. Test both the happy path AND the edge cases
5. Refactoring is normal — same problem, better solution = growth
6. Error messages are your friend — read them carefully
7. One problem → multiple solutions → pick the cleanest one
```

---

## 🏆 Milestones

- Discovered list comprehension on own: `[j for i in nested for j in i]`
- Caught teacher's mistake (Bubble sort in lists, max() usage)
- Solved 30-min stuck problem without help
- Built 4 different solutions for the same list merge problem
- Refactored code to cleaner version unprompted

---

*"Koi bhi AI ya teacher tumhe programmer nahi bana sakta — sirf tum khud bana sakte ho."*
