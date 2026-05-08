# MiniMacro Two-Pass Macroprocessor

## Project Description

This project implements a simple Two-Pass Macroprocessor for a user-defined language called MiniMacro using Python.

The macroprocessor supports:
- Macro definitions
- Macro invocation
- Parameter handling
- Macro expansion
- Error handling

The project demonstrates the working of a macroprocessor using predefined keywords and sample user programs.

---

# Predefined Keywords

| Keyword | Purpose |
|----------|----------|
| macro | Start macro definition |
| define | Define macro name and parameters |
| local | Declare local variables |
| exit | Exit macro execution |
| mend | End macro definition |
| use | Invoke macro |

---

# Features

- Two-pass macroprocessor
- Macro Name Table (MNT)
- Macro Definition Table (MDT)
- Parameter replacement
- Macro expansion
- Error handling
- User input support

---

# Pass 1 Functions

Pass 1 performs:
- Detection of macro definitions
- Storage of macro information in MNT
- Storage of macro body in MDT

---

# Pass 2 Functions

Pass 2 performs:
- Macro call detection
- Parameter mapping
- Macro expansion
- Final expanded code generation

---

# Error Handling

The project handles the following errors:

- Undefined macro
- Duplicate macro definition
- Missing mend
- Incorrect parameters
- Missing define keyword
- Missing macro name

---

# Technologies Used

- Python
- GitHub

---

# File Structure

```text
MiniMacroProcessor/
│
├── macro.py
├── README.md

#Input

macro
define SUM &A,&B
local TEMP
LOAD &A
ADD &B
STORE RESULT
exit
mend

START
use SUM NUM1,NUM2
END
DONE