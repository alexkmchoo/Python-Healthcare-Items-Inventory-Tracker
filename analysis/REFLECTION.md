# Written Reflection

> **Instructions (delete before your final push):** this file has six
> required sections. Fill each one in based on what you actually built,
> not a generic textbook answer. Every block like this one, starting with
> **Instructions (delete before your final push)**, is guidance from us.
> **Delete each one, and every `_TODO_`, once you've written your
> answer.** Keep the `##` headings and your own writing.

## Assumptions (Question, Assumption, Risk)

1. Assumption 1
   - **Question:** : What do the empty lines in the datafile mean?
   - **Assumption:** : I assume they are for spacing because there is no delimiter seperating blank values
   - **Risk:** : I risk wrong calcuation if the lines meant something, so I would ask Priya whether these lines mean anything or not.
2. Assumption 2
   - **Question:** : What happens if the remove command asks to remove more than what we actually have in stock?
   - **Assumption:** : I remove the transaction as a whole so we aren't left with any negative numbers
   - **Risk:** : The data entry might be right, but the stock count might be wrong or vice versa.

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

> **Instructions (delete before your final push):** paste one prompt you
> actually used with an AI during this sprint, word for word, in the box
> below. Then fill in the four lines under it:
>
> - **Technique:** which technique(s) it uses (Task / Context / Evidence /
>   Output, one-shot, XML tags, plan mode, tests and edge cases), and
>   where each one shows up in the prompt.
> - **What came back:** the AI's answer, trimmed but not reworded.
> - **How I checked it:** one concrete check you ran yourself: a case you
>   worked by hand, a test you wrote, or re-running your code on your
>   data file.
> - **What the check showed:** was the answer right, partly right, or
>   wrong? What did you keep, change or throw out?
>
> Didn't use AI? Write the prompt you would have used, label it "not
> sent", and run the same check on your own code instead.

```text
(paste your prompt here)
```

- **Technique:** _TODO_
- **What came back:** _TODO_
- **How I checked it:** _TODO_
- **What the check showed:** _TODO_
