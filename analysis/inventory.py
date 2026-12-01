"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json

DATA_FILE = "/Users/alexc/Documents/mod1project/Python-Sporting-Goods-Inventory-Tracker/data/healthcare_transactions.txt"

class MedicalInventory:
    """Represents medical item in inventory with tracking"""
    low_general = 13
    low_specific = {"PPE": 20,
    "Wound Care" : 20,
    "Equipment" : 10,
    "Medication" : 15
    }

    def __init__(self, name, quantity, category):
        self.name = name
        self.quantity = quantity 
        self.category = category
        # we don't add command here as an attribute because we don't actually call it
    def __str__(self):
            return f"Name: {self.name}, Quantity: {self.quantity}, Category: {self.category}"       
    def is_low_stock(self):
        """Returns true if the quantity is at or below the quantity's cutoff"""
        cutoff = self.low_specific.get(self.category, self.low_general)
        return 0 <= self.quantity <= cutoff
    def to_dict(self):
        return {"name" : self.name,
                "quantity" : self.quantity,
                "category" : self.category,
                "low_stock" : self.is_low_stock(),
                }
    
    def add_stock(self, amount):
        if amount <= 0:
            return False, "Amount must be a positive number"
        self.quantity += amount
        return True, "Stock successfully added!"
    def reduce_stock(self, amount):
        if amount <= 0:
            return False, "The stock can't be changed with this amount because it's either a zero or negative"
        if amount > self.quantity:
            return False, "Your amount will be negative"
        self.quantity -= amount
        return True, "Stock reduced successfully!"

# masks = MedicalInventory("Surgical Face Masks", 29, "PPE") 
# gloves = MedicalInventory("Nitrile Exam Gloves (M)", 20, "PPE")
# testing to see if the method works
# print(masks.is_low_stock()) 
# This should print out False because 29 > 20, meaning we don't need to restock
# print(gloves.is_low_stock())
# # This should print out False because 20 = 20, meaning we we are at the threshold, we need to restock

def get_quantity(item):
    '''returns an item's quantity'''
    return item.quantity
    # gets the quantity of the items, so I can call it in my low stock finder function

def low_stock_finder(items):
    '''return a dict of category sorted by lowest quantity'''
    # making a function here to support my summarizer of running totals
    low = {}
    # created a dict called low
    for item in items.values():
        if item.category not in low:
            low[item.category] = []
            # if its not in low, we set it equal to list
        if item.is_low_stock():
            low[item.category].append(item)
            # if its considered low stock, we add it to our low dict
    for group in low.values():
        group.sort(key = get_quantity)
        # sort by lowest quantity first
    return low



# Use this docstring as the model for the ones you write below: what the function does, what it takes, and what it returns.
def read_batch_file(filepath):
    """ Read the batch file at `filepath` and return a list of its lines (strings), unchanged"""
    with open(filepath) as f:
        lines = f.read().splitlines()
    return lines

field_count = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}
# set what each field should hold 
def validate_line(line):
    """Checks the line and returns True along with the correct fields if valid and False and reason if not"""
    line = line.strip()
    if line == "":
        return False, "Blank line"
    parts = line.split(',')
    records = []
    for x in parts:
        records.append(x.strip())
    command = records[0].upper()
    # automatically change all commands to uppercase, since thats the majority format
    if command not in field_count:
        return False, "Unknown command, its not ADD, REMOVE, or SEARCH"
        # catches any mistyped commands or random commands
        # Kept getting a KeyError, even though I have something that catches it, so moved this above the length check and it worked
    if len(records) != field_count[command]:
        return False, f"The number of fields must equal the stated field count. I got: {len(records)}"
        # We stated the number of fields each command must have , this checks it so we can safely move on
    name = records[1]
    if name == "":
        return False, "Missing a name here"
        # if there isn't a name, we return false
    if command == "SEARCH":
        return True, (command, name, None, None)
        # decided None, None instead of "", "" so it shows there is No data
        # returns the correct field format for search, since it doesn't have quantity nor category
        # included this so the next part runs when we use records[2] after, since records[2] doesn't exist in search
    try:
        quantity = int(parts[2].strip())
        # was going to do this without a try, but an error came up because in the dataset there is a "five" in the quantity column
    except ValueError:
        return False, f"'{parts[2]}' is not a whole number"
    if quantity <=0:
        return False, "quantity must be greater than 0"
        # can't have negative numbers 
    if command == "REMOVE":
        return True, (command, name, quantity, None)
        # return the correct field format for remove, since it doesn't have a category
        # included this here so records[3] after this can be used since remove doesn't have that third index
    category = records[3]
    if category == '':
        return False, "Missing a category here"
        # if there isn't a category value, we return false
    return True, (command, name, quantity, category)
    # otherwise return the correct field format

# print(validate_line("ADD, Surgical Masks, 90, PPE"))
# # perfect one
# print(validate_line("add, Surgical Masks, 7, PPE"))
# # lowercase, checking if the upper works
# print(validate_line("random, Surgical Masks, 7, PPE"))
# # checking to see if non command works, got a keyerror instead of continuing with the next print
# print(validate_line("RAMOVE, Surgical Masks, 90, PPE"))
# # checking to see if a mistyped command will get caught
# print(validate_line("ADD, Surgical Masks, 7 million, PPE"))
# # checking to see if a non-integer would work, got the keyerror above this print line, but when commented out, it did catch it
# print(validate_line("Search, Surgical Masks, 90, PPE"))
# # checking to see if a fieldout error would be caught and continue running
# print(validate_line("SEARCH, Surgical Masks"))
# # safety print to see if it prints the actual correct field out
    


    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.



def process_transactions(lines):
    """Prints a line skipped and reason why it's skipped"""
    stock = {}
    for linenumber, line in enumerate(lines, start=1):
        # want to count/show line by line, which is why we use enumerate here
        if line.strip() == "":
            continue
        ok, reason = validate_line(line)
        if not ok:
            print(f"This line {linenumber} is skipped: {line} | This is why: {reason}")
            continue
        command, name, quantity, category = reason
        item = find_item(stock, name)
        if command == "ADD":
            if item is None:
                stock[name.strip().lower()] = MedicalInventory(name,quantity,category)
                # if item isn't in the inventory yet, we create a new entry in stock
                # strip the extra spaces, lower everything for name matching before we put it into stock
            elif item.category != category:
                print(f"This line {linenumber} is skipped: {line} | Item's name is already inside the category")
                # if it's already in stock, we print it's already in there
            else:
                ok, reasontwo = item.add_stock(quantity)
                if not ok:
                    print(f"This line {linenumber} is skipped: {line} | This is why: {reasontwo}")
        if command == "REMOVE":
            if item is None:
                print(f"This line {linenumber} is skipped: {line} |  It can't be removed because '{name}' doesn't exist")
                # can't remove because name doesn't exist
                # included this in remove because I hand counted two false names under the remove command
            else:
                ok, reasontwo = item.reduce_stock(quantity)
                # called my reduce stock method here to skip the lines where it will go negative
                if not ok:
                    print(f"This line {linenumber} is skipped: {line} | This is why: {reasontwo}")
        if command == "SEARCH":
            if item is None:
                print(f"Line {linenumber} is skipped| This is why: {name} was not found")
    return stock

# test = ["ADD, Surgical Masks, 90, PPE",
#           "",
#           "add, Surgical Masks, 7, PPE",
#           "random, Surgical Masks, 7, PPE",
#           "",
#           "RAMOVE, Surgical Masks, 90, PPE",
#           "ADD, Surgical Masks, 7 million, PPE",
#           "Search, Surgical Masks, 90, PPE",
#           "SEARCH, Surgical Masks",
# ]
# result = process_transactions(test)
# print(result)
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    


def find_item(items, name):
    """Find and return an item from a dictionary that also catches case sensitive names"""
    cleaned_matching = name.strip().lower()
    # wanted matching names so it gets any thing we type in, otherwise this isn't necessary
    return items.get(cleaned_matching)

# tester = {"digital thermometers": MedicalInventory("Digital Thermometers", 90,"Equipment"),
#           "adhesive bandages": MedicalInventory("Adhesive Bandages",4,"Wound Care"),
#           "compression stockings": MedicalInventory("Compression Stockings",21,"Wound Care")
#           }

# print(find_item(tester, "DIGITAL THERMOMETERS"))
# print(find_item(tester, "adhesive bandages"))
# print(find_item(tester, "  COmpression stockINGS    "))
# print(find_item(tester, "Acetaminophen"))

def export_to_json(items, filepath="inventory.json"):
    """Convert each item to a dict and writes it to a JSON file"""
    data = []
    for item in items.values():
        data.append(item.to_dict())
        # changing into a dict, so its loadable onto JSON
        # got an serilization error before changing it into a dict
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

def print_summary(items):
    """Print every item plus a low stock summary for all items"""

lines = read_batch_file(DATA_FILE)
items = process_transactions(lines)
print("Total lines: ",len(lines))
print_summary(items)
export_to_json(items)
# not included : write a function here for summary of total stock, ask in presentation tomorrow or get feedback
# would be something like for item in items.value(), print the value 
print("Low stock items grouped by category:")
low_stock = low_stock_finder(items)
for category, name in low_stock.items():
    # unpacking into my low stock variable items
    print(f"---- {category} ----")
    # printing a title type format
    if name:
        for item in name:
            print(f"{item.name}: {item.quantity}")
            # prints which name and the quantity in the low_stock function
    else:
        print("Nothing is low stock! No neeed to restock right now!")
        # otherwise print nothing is low
