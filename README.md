# Student Grade Manager

A simple Python command-line application for recording student grades and calculating averages.

## Features

- Add a student and their grades
- Update a student's grades by entering the same name again
- Calculate the average grade automatically
- Convert averages into letter grades (A–F)
- Validate that grades are numeric and between 0 and 100
- Display results for all students

## Requirements

- Python 3.8 or newer
- No external packages required

## Run the project

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

On some systems, use `python3 main.py`.

## Grade scale

| Average | Letter |
|---|---|
| 90–100 | A |
| 80–89.99 | B |
| 70–79.99 | C |
| 60–69.99 | D |
| Below 60 | F |

## Example

```text
=== Student Grade Manager ===
1. Add or update a student
2. View all student results
3. Exit
Choose an option (1-3): 1
Student name: Alex
Enter grades separated by commas (example: 85, 90, 78): 85, 90, 78
Added Alex successfully.
```

## About

This is a beginner programming project created for learning Python fundamentals such as functions, dictionaries, loops, input validation, and basic data processing.
