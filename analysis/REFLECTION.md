# Written Reflection

## Assumptions (Question, Assumption, Risk)

1. Assumption 1
   - **Question:** : What is considered a good low stock number/ should it be per item or per category?
   - **Assumption:** : I assume it is 20 for PPE and wound care and 15 for medicine and 10 for equipment. I also assume it's per category because if they run out of masks as well                        that might also be an issue and not just the gloves
   - **Risk:** : I risk wrong calculation, I risk running out of equipment sooner if these low stock numbers are too low. I also risk setting not as important items as low stock                   on the same scale as those Priya explicitly said were important like gloves and gauze pads
2. Assumption 2
   - **Question:** : How many people are coming in that leads us to add or remove an amount for certain items?
   - **Assumption:** : I assume that its a calculated decision and there is predictable data to back this decision making. 
   - **Risk:** : If anything changes for any reason, say covid, where a lot of people are coming in, relying on such historical datas could cause a loss due to understocking.

## The 3+ edge cases you found and handled

| Line number | Line | What's wrong? | Does my code skip or fix it? |
| --- | --- | --- | --- |
| 147 | ADD,Saline Solution 500mL,five,Medication | The "five" should be an integer so we can perform arthmetic on it. | My code catches it and skips this line (and any line that has a string or blank in the quantity index) |
| 283 | add,Surgical Face Masks,5,PPE | The "add" should follow the rest of the format and be all uppercase | My code fixes this automatically by changing it through command[0].upper() | 
| 328 | ADDD,Blood Pressure Cuffs,5,Equipment | There is a misspelled command here | My code catches this and skips this line (and any other misspelled or incorrectly typed command) instead of fixing it and labels it as an unknown command, it must be ADD, REMOVE, or SEARCH
| 348 | ADD,  Hand Sanitizer 8oz  ,7,PPE | There shouldn't be spaces before nor after the name of the item | My code fixes this automatically when we do .strip(), which strips the surrounding spaces around the string |
| 358 | ADD,Elastic Bandages,7,Wound Care,extra,fields | There are extra fields | My code catches this and skips the line instead of fixing it, labeling it as "number of fields must be equal to stated number of fields" |

## Function scope  
Variables created inside one of my functions only lives inside those functions. It dies when the function returns something. Some examples in the code are my items variable and my lines variable. Items is used at the bottom of the code and also in find_items(items, name). They can have the same name and it won't change anything.
My validate_line function has line = line.strip() in it, but line is also used in {line} in the process_transactions function. If it shared, it would quietly overwrite another which is exactly what Priya is worried about. She says "And if a line in our log is wrong, I need to know about it. It can't quietly change our counts"

## Search complexity: linear scan vs. dict lookup

My items live in a dict keyed by name. 'find_item' looks up an item using .get() after its been cleaned with .strip().lower(). 'find_item' is an O(1) on average for a dict lookup. Even if the workload grows from 25 items to 10,000 it still searches it up by key name, so the lookup time stays the same.

## AI-assisted edge-case discovery

One of two ways  
**First:**  
Here is my code [paste code]. Here is the errors that I've tested it on and these are results of the errors it catches [list/paste results]. List unexpected input, datatypes, and more that could break the code 

**Check** :  
Test each result the AI gives you. Say it gives you a integer string check. You write a test code that includes that check. You can also combine by testing multiple catches AI gives you by with multiple errors by putting them in a list like
```python
test = ["Search, Surgical Masks, 90, PPE","ADD, Surgical Masks, 7 million, PPE"]
```
You then call your function on the new list you made to test multiple inputs. In this case we'd be checking for uppercase for the commands, wrong field count, and string formatted quantity.  

**Second:**  
Here is my dataset [paste dataset]. Here is the code I made already [paste code]. These are some errors I've counted by hand. List unexpected input, datatypes, and more that could break the code.  

**Check** :  
You would check it the same way, but this AI prompt gives it access to your datafile and it can catch all the bad inputs in your specific dataset rather than guessing common bad inputs.



## One real AI prompt, checked

I always prime my AI tool of choice with:  
"Don't give me the code. Instead, teach me and guide me in the right direction"

```This is my code:
def read_batch_file(filepath):
    """ Read the batch file at `filepath` and return a list of its lines (strings), unchanged"""
    with open(filepath) as f:
        lines = f.read().splitlines()
    return lines

field_count = {"ADD": 4, "REMOVE": 3, "SEARCH": 2}
# set what each field should hold 
def validate_line(line):
    """TODO: write your own docstring. What makes an ADD, REMOVE, or
    SEARCH line valid? What do you return for a valid line, and what for
    an invalid one?"""
    line = line.strip()
    if line == "":
        return False, "Blank line"
    parts = line.split(',')
    records = []
    for x in parts:
        records.append(x.strip())
    command = records[0].upper()
    # automatically change all commands to uppercase, since thats the majority format
    if len(records) != field_count[command]:
            return False, f"The number of fields must equal the stated field count. I got: {len(records)}"
    if command not in field_count:
        return False, "Unknown command, its not ADD, REMOVE, or SEARCH"
        # catches any mistyped commands or random commands
        # Kept getting a KeyError, even though I have something that catches it, so moved this above the length check and it worked
        # We stated the number of fields each command must have , this checks it so we can safely move on
    name = records[1]
    if name == "":
        return False, "Missing a name here"
        # if there isn't a name, we return false
    if command == "SEARCH":
        return True, (command, name, None, None)
        # included this so the next part runs when we use records[2] after, since records[2] doesn't exist in search
    try:
        quantity = int(parts[2].strip())
        # was going to do this without a try, but an error came up because in the dataset there is a "five" in the quantity column
    except ValueError:
        return False, f"'{parts[2]}' is not a whole number"
    if quantity <=0:
        return False, "quantity must be greater than 0"
    if command == "REMOVE":
        return True, (command, name, quantity, None)
        # included this here so records[3] after this can be used since remove doesn't have that third index
    category = records[3]
    if category == '':
        return False, "Missing a category here"
        # if there isn't a category value, we return false
    return True, (command, name, quantity, category)

print(validate_line("ADD, Surgical Masks, 90, PPE"))
# perfect one
print(validate_line("add, Surgical Masks, 7, PPE"))
# lowercase, checking if the upper works
print(validate_line("random, Surgical Masks, 7, PPE"))
# checking to see if non command works, got a keyerror instead of continuing with the next print
print(validate_line("RAMOVE, Surgical Masks, 90, PPE"))
# checking to see if a mistyped command will get caught
print(validate_line("ADD, Surgical Masks, 7 million, PPE"))
# checking to see if a non-integer would work, got the keyerror above this print line, but when commented out, it did catch it
print(validate_line("Search, Surgical Masks, 90, PPE"))
# checking to see if a fieldout error would be caught and continue running
print(validate_line("SEARCH, Surgical Masks"))
# safety print to see if it prints the actual correct field out

I'm getting a keyerror here for my "random" command check even though I have something that catches it, which is if command not in field_count:
      return False, "Unknown command, its not ADD, REMOVE, or SEARCH"

Why?
```

**Technique:**  
I used task here : I'm getting a keyerror here for my "random" ... why?. I also used context by providing the code along with the testing data. Evidence was used when I said I have something that cacthes it and pasted my line of code that did. Output was primed at the beginning when I say don't give me the code. Tests/edge cases were provided when I called validate_lines with my test data.  

**What came back:**  
The KeyError comes from the order of your two checks, and you can find it by tracing the random line one step at a time.
Trace "random, Surgical Masks, 7, PPE"
command becomes "RANDOM".
The next thing Python runs is your field-count check. To evaluate it, Python has to look up field_count["RANDOM"].
field_count only has three keys: ADD, REMOVE, and SEARCH. There's no "RANDOM", so Python raises a KeyError right there, in the middle of that line.
Your "unknown command" check is on the lines below, so Python never reaches it.
The idea to take from this
An if check only protects the lines that run after it. Your unknown-command check does catch the bad command, but only if it gets to run first. Right now the line that crashes executes before the line meant to prevent the crash  

**How I checked it:**  
AI told me "Your "unknown command" check is on the lines below, so Python never reaches it." and "only if it gets to run first". I didn't really have to make a check for this, instead I switched the order around and placed the command check ahead of my length check (swapped the order) and my testing worked  

**What the check showed:**  
Again, I didn't have to check this, since I already had my testing written out, I simply just swapped the order like AI told me to


# Above and Beyond  
This is the reflection for the above and beyond section

## Debug Challenge  
|Line | Code | Error | How I fixed it| Why? |
| --- | --- | --- | --- | --- |
| 17 | return self.total / len(self.grades)| self.total was never identified as an attribute | return sum(self.grades) / len(self.grades) | Assuming the code was meant to produce the total, we do this by using sum() instead |
| 23 | for i in range(len(students) - 1): | There is a - 1 here| Removed the -1 , we can also just loop it | It causes an off-by-one error |
| 35 | passing = student | This sets passing to student | passing.append(student) | I put the student onject into the passing list we created, instead of overwriting it |

## Preview Pandas  
Pandas gave an output of the total per category, whereas my code did the total per item name. In the pandas code it only deals with ADD commands (df[df["command"] == "ADD"]), meaning although it does catch the errors like string quantities (assuming through errors="coerce"), our totals could never be the same and it doens't catch all the errors and the rest disappears unlike my code.
