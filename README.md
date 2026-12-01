# Programming Fundamentals Project: Inventory Tracker

**Replace this README before submitting your final project with:**


- **Key decisions:** your class attributes and why, your main assumption,
  and your search approach with its Big-O.
- **How to run it:** the exact command.
- **Reflection:** 2-3 bullets on what you learned and what you'd improve,
  linking to `analysis/REFLECTION.md`.

Write it for an employer who has never seen this assignment.

# Health Clinic Inventory Tracker
A python inventory tracker built for Priya who needs to track stock levels, indenfiy which items are low stock and catch invalid log lines

## Buisness Scenario  
Priya, who is a supply coordinator at a community health clinic needs to know whats running low in each supply category. It is an issue if she runs out of gloves or gauze mid-appointment and not just an inconvienece.
Priya also wants to know if anything in the data is wrong because it can mess up the counts.
This matters because things like gloves and guaze are essential in a healthcare setting. They can make do with lower counts of say a certain medication because there are alternatives but there are no alternatives to gloves and guaze pads. PPE and wound care in general will be more important than say equipment and medication.

## What it does  
Reads the data transaction file line by line while skipping blanks  
Valiates each ADD, REMOVE, and SEARCH line for :  
- correct and case sensitive command names
- correct field count 
- valid, empty, or case sensitive names
- non-integer or empty quantities
- case sensitive or empty category names  

States every invalid line skipped with a reason instead of quietly skipping them, which is what Priya wants  
Updates inventory to whats in stock and whats low stock  
Exports final inventory state to JSON  

## Findings  
A total of 21 lines were skipped 

| Why? | Total | Lines |
| --- | --- | --- |
| Removing more than in stock | 12 | 74, 90, 130, 152, 161, 180, 252, 264, 357, 379, 395, 427 |
| Quantity is not a whole number | 3 | 141, 147, 155 |
| Item wasn't added | 2 | 221, 226 |
| Incorrect field count | 2 | 358, 374 |
| Incorrect command | 1 | 328 |
| Missing name | 1 | 383 |  

Low stock
| Category | Low/Stocked | Which item is low and how much do we have? |
| --- | --- | --- |
| PPE | Stocked | N/A |
| Wound Care | Low | Elastic Bandages : 1 Cotton Swabs : 17 |
| Equipment | Low | Blood Pressure Cuffs : 0 |
| Medication | Stocked | N/A |

## Key Decisions   

## How to run it  
1. Move to the folder containing the python file
When you open a new terminal, move into the folder that has the python file you do this by doing :
```bash
cd mod1project/Python-Sporting-Goods-Inventory-Tracker/analysis
```

2. Once you are in there, type this into the terminal :
```python
python3 inventory.py
```

You can also press the play button on the top right corner on VScode !

## Reflection


### 1. Start in a new folder

Work in a folder that is **not** inside an existing git repo. Check with:

```bash
git status
```

You want to see `fatal: not a git repository`. If you see a branch name
instead, `cd` somewhere else first, such as a new `marcy-projects` folder.

### 2. Use the template, not Fork

On this repo's GitHub page, click **"Use this template" → "Create a new
repository."** Don't click **Fork**: a fork stays linked to Marcy's repo,
and this project is yours. Name it something like `inventory-tracker` and
keep it **public**.

### 3. Clone your new repo

From **your** new repo's page (not the template), copy the HTTPS URL from
the green **Code** button:

```bash
git clone <the URL you copied>
cd <your-repo-name>
```

### 4. Check `.gitignore`

Your repo already has a `.gitignore`. Confirm it has these lines, or create
the file with them if it's missing:

```
.DS_Store
.vscode/
__pycache__/
*.pyc
.venv/
venv/
```

- `.DS_Store`: Mac folder files that have nothing to do with your project.
- `.vscode/`: your personal VS Code settings.
- `__pycache__/` and `*.pyc`: files Python generates when it runs your
  code.
- `.venv/` and `venv/`: a Python virtual environment, if you make one to
  install pandas for Above & Beyond.

Don't ignore `inventory.json`. It's your script's output, and it's part of
your project.

### 5. Put your name on the LICENSE

`LICENSE` is the MIT License, which lets others reuse your code with
credit. Open it and replace `[YOUR NAME]` with your name, then commit:

```bash
git add LICENSE
git commit -m "add my name to LICENSE"
```

## The project

- Pick your stakeholder in `PROJECT_OVERVIEW.md` **and delete the other 3 data
  files in `data/`**.
- Open `CHECKLIST_RUBRIC.md`. The MVP checklist at the top is the
  minimum to pass (it's also in the LMS), then Above & Beyond, then a
  day-by-day plan, and the rubric at the bottom.
- Write your code in `starter/inventory.py` and your reflection in
  `starter/REFLECTION.md`.
- Run your script from the repo's **top folder**, not from inside
  `starter/`, or Python won't find `data/`:

  ```bash
  python3 starter/inventory.py
  ```

- Commit as you go, not all at the end.

## Before you submit

Your final repo is for employers, not for school. Before your final push:

- **Delete `CHECKLIST_RUBRIC.md` and `PROJECT_OVERVIEW.md`.** They're school-facing and stay in the LMS.
- **Delete every Instructions (delete before your final push) block and
  every `_TODO_` in `starter/REFLECTION.md`.** Keep the headings and your
  answers.
- **Rename the `starter` folder to `analysis`:**

  ```bash
  git mv starter analysis
  ```

  Then run it with `python3 analysis/inventory.py`.
- Replace this README with your own, using the sections at the top.
