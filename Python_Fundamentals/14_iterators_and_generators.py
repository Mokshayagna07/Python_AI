# Iterators let you walk through items one by one.
# Generators create iterators in a simple and memory-friendly way.
# They help when data is large, like logs, files, or AI datasets.
# yield pauses a function and returns the next value later.
# This file compares iterables, iterators, yield, and return.

# ------------------------------------------------------------
# 1. Iterable vs iterator
# ------------------------------------------------------------
# Iterable: something you can loop over (list, tuple, string, dict)
# Iterator: object that gives the next item using next()

student_names = ["Aisha", "Rohan", "Meera"]  # iterable

# iter() converts an iterable into an iterator
name_iterator = iter(student_names)

print(next(name_iterator))  # first item
print(next(name_iterator))  # second item
print(next(name_iterator))  # third item
# Expected output:
# Aisha
# Rohan
# Meera


# ------------------------------------------------------------
# 2. StopIteration
# ------------------------------------------------------------
# When no items remain, next() raises StopIteration

marks_iterator = iter([80, 90])
print(next(marks_iterator))
print(next(marks_iterator))

try:
    print(next(marks_iterator))
except StopIteration:
    print("No more marks left.")
# Expected output:
# 80
# 90
# No more marks left.


# ------------------------------------------------------------
# 3. Generator functions and yield
# ------------------------------------------------------------
# A generator function uses yield instead of return
# Each next() call continues from where it last paused

def count_up_to(limit: int):
    number = 1
    while number <= limit:
        yield number          # pause and send out current number
        number += 1


counter = count_up_to(3)
print(next(counter))
print(next(counter))
print(next(counter))
# Expected output:
# 1
# 2
# 3

# You can also loop over a generator
for value in count_up_to(2):
    print("Value:", value)
# Expected output:
# Value: 1
# Value: 2


# ------------------------------------------------------------
# 4. Difference between yield and return
# ------------------------------------------------------------
# return: ends the function and sends back one final result
# yield: pauses the function and can send many results over time

def with_return():
    return ["Mouse", "Keyboard"]  # builds and returns full list at once


def with_yield():
    yield "Mouse"                 # sends one item, then pauses
    yield "Keyboard"              # sends next item later


print(with_return())
print(list(with_yield()))
# Expected output:
# ['Mouse', 'Keyboard']
# ['Mouse', 'Keyboard']


# ------------------------------------------------------------
# 5. Generator expressions
# ------------------------------------------------------------
# Like list comprehensions, but with () instead of []
# They create values lazily (one at a time)

marks = [40, 55, 70, 85]
passing = (mark for mark in marks if mark >= 50)  # generator expression

print(next(passing))
print(next(passing))
print(list(passing))  # remaining values
# Expected output:
# 55
# 70
# [85]


# ------------------------------------------------------------
# 6. Practical example: process large data without loading all
# ------------------------------------------------------------
# In AI engineering, datasets and logs can be huge.
# Generators help stream records one by one to save memory.
# FastAPI apps can also stream responses using similar ideas.

def read_records(records):
    # Pretend each item is one line from a big file or API page
    for record in records:
        yield record.strip()


sample_log_lines = [
    " user=Aisha action=login ",
    " user=Rohan action=predict ",
    " user=Meera action=logout ",
]

print("Processing log stream:")
for line in read_records(sample_log_lines):
    print("Clean record:", line)
# Expected output:
# Processing log stream:
# Clean record: user=Aisha action=login
# Clean record: user=Rohan action=predict
# Clean record: user=Meera action=logout


def batch_texts(texts, batch_size: int):
    # Useful for AI model inference in small batches
    batch = []
    for text in texts:
        batch.append(text)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


prompts = ["q1", "q2", "q3", "q4", "q5"]
print("AI prompt batches:")
for prompt_batch in batch_texts(prompts, 2):
    print(prompt_batch)
# Expected output:
# AI prompt batches:
# ['q1', 'q2']
# ['q3', 'q4']
# ['q5']
