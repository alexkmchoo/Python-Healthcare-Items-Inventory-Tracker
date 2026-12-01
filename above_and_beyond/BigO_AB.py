import random  # Python's built-in module for random values
class MedicalInventory:
    """Represents medical item in inventory with tracking"""
    low_general = 13
    low_specific = {"PPE": 20,
    "Wound Care" : 20,
    "Equipment" : 10,
    "Medication" : 15
    }

    def __init__(self, name, quantity, category):
        """initializing my attributes"""
        self.name = name
        self.quantity = quantity 
        self.category = category

def find_item(items, name):
    """Find and return an item from a dictionary that also catches case sensitive names"""
    cleaned_matching = name.strip().lower()
    # wanted matching names so it gets any thing we type in, otherwise this isn't necessary
    return items.get(cleaned_matching)

def make_batch(size):
    # make an empty list called batch
    categories = list(MedicalInventory.low_specific)
    batch = []
    for i in range(size):
        batch.append(MedicalInventory(f"Inventory{i}",random.randint(0, 50), random.choice(categories)))
    return batch

def find_by_item_linear(item, name):
    for x in item:
        if x.name == name:
            return x
    return None

def time_lookup(item):
    return {x.name: x for x in item}
import time
import numpy as np

sizes = [100,10000,100000]

for size in sizes:
    batch = make_batch(size)
    lookup = build
    start = time.perf_counter()
    find_by_item_linear(batch, "NotThere")
    linear_time = np.round((time.perf_counter() - start),7)
    start = time.perf_counter()
    lookup.get("NotThere")
    # time lookup.get("NotThere") the same way, as dict_time
    dict_time = np.round((time.perf_counter() - start),7)
    # make somethign called dict_time bc it's in the print 
    print(size, linear_time, dict_time)

