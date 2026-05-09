# ============================================================
#               MINIMACRO MACROPROCESSOR PROJECT
# ============================================================
#
# Project Type : Two-Pass Macroprocessor
# Language     : Python
#
# Predefined Keywords:
# 1. macro
# 2. define
# 3. local
# 4. exit
# 5. mend
# 6. use
#
# Features:
# ✔ Two-pass macroprocessor
# ✔ MNT (Macro Name Table)
# ✔ MDT (Macro Definition Table)
# ✔ PNTAB (Parameter Name Table)
# ✔ KPDTAB (Keyword Parameter Default Table)
# ✔ ALA (Argument List Array)
# ✔ Parameter handling
# ✔ Macro expansion
# ✔ Error handling
# ✔ User input support
#
# ============================================================


# ============================================================
# GLOBAL DATA STRUCTURES
# ============================================================

MNT = {}          # Macro Name Table
MDT = []          # Macro Definition Table

PNTAB = {}        # Parameter Name Table
KPDTAB = {}       # Keyword Parameter Default Table

ALA = []          # Argument List Array

expanded_code = []


# ============================================================
# DISPLAY FUNCTIONS
# ============================================================

def print_heading(title):

    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)


# ============================================================
# PASS 1 : MACRO DEFINITION PROCESSING
# ============================================================

def pass1(program_lines):

    print_heading("PASS 1 : MACRO PROCESSING")

    i = 0

    while i < len(program_lines):

        line = program_lines[i].strip()

        # ----------------------------------------------------
        # Detect macro keyword
        # ----------------------------------------------------
        if line.lower() == "macro":

            print("\nMacro Definition Found")

            i += 1

            # ------------------------------------------------
            # Check incomplete macro
            # ------------------------------------------------
            if i >= len(program_lines):

                print("ERROR: Incomplete Macro Definition")
                return False

            # ------------------------------------------------
            # Read define line
            # Example:
            # define SUM &A,&B
            # ------------------------------------------------
            define_line = program_lines[i].strip()

            parts = define_line.split()

            # ------------------------------------------------
            # Missing define keyword
            # ------------------------------------------------
            if len(parts) == 0 or parts[0].lower() != "define":

                print("ERROR: Missing 'define' keyword")
                return False

            # ------------------------------------------------
            # Missing macro name
            # ------------------------------------------------
            if len(parts) < 2:

                print("ERROR: Macro name missing")
                return False

            macro_name = parts[1]

            print(f"Macro Name : {macro_name}")

            # ------------------------------------------------
            # Duplicate macro check
            # ------------------------------------------------
            if macro_name in MNT:

                print(f"ERROR: Duplicate Macro '{macro_name}'")
                return False

            # ------------------------------------------------
            # Read parameters
            # ------------------------------------------------
            parameters = []

            if len(parts) > 2:

                parameters = parts[2].split(",")

            # =================================================
            # STORE PARAMETERS IN PNTAB
            # =================================================

            PNTAB[macro_name] = []

            for param in parameters:

                # --------------------------------------------
                # Keyword parameter support
                # Example:
                # &A=10
                # --------------------------------------------
                if "=" in param:

                    pname, default = param.split("=")

                    PNTAB[macro_name].append(pname)

                    KPDTAB[pname] = default

                else:

                    PNTAB[macro_name].append(param)

            print(f"Parameters : {PNTAB[macro_name]}")

            # ------------------------------------------------
            # Store MNT Entry
            # ------------------------------------------------
            mdt_pointer = len(MDT)

            MNT[macro_name] = {

                "params": PNTAB[macro_name],

                "mdt_index": mdt_pointer

            }

            i += 1

            mend_found = False

            # ------------------------------------------------
            # Store macro body into MDT
            # ------------------------------------------------
            while i < len(program_lines):

                body_line = program_lines[i].strip()

                # ------------------------------------------------
                # End of macro definition
                # ------------------------------------------------
                if body_line.lower() == "mend":

                    MDT.append("mend")

                    mend_found = True

                    print("Macro Stored Successfully")

                    break

                MDT.append(body_line)

                i += 1

            # ------------------------------------------------
            # Missing mend error
            # ------------------------------------------------
            if not mend_found:

                print("ERROR: 'mend' missing")
                return False

        i += 1

    return True


# ============================================================
# PRINT MNT
# ============================================================

def print_mnt():

    print_heading("MACRO NAME TABLE (MNT)")

    if len(MNT) == 0:

        print("No Macros Defined")
        return

    for macro in MNT:

        print(f"\nMacro Name : {macro}")
        print(f"Parameters : {MNT[macro]['params']}")
        print(f"MDT Index  : {MNT[macro]['mdt_index']}")


# ============================================================
# PRINT MDT
# ============================================================

def print_mdt():

    print_heading("MACRO DEFINITION TABLE (MDT)")

    if len(MDT) == 0:

        print("MDT Empty")
        return

    for index, line in enumerate(MDT):

        print(f"{index} -> {line}")


# ============================================================
# PRINT PNTAB
# ============================================================

def print_pntab():

    print_heading("PARAMETER NAME TABLE (PNTAB)")

    if len(PNTAB) == 0:

        print("PNTAB Empty")
        return

    for macro in PNTAB:

        print(f"\nMacro : {macro}")

        for index, param in enumerate(PNTAB[macro], start=1):

            print(f"{index} -> {param}")


# ============================================================
# PRINT KPDTAB
# ============================================================

def print_kpdtab():

    print_heading("KEYWORD PARAMETER DEFAULT TABLE (KPDTAB)")

    if len(KPDTAB) == 0:

        print("No Keyword Parameters")
        return

    for key in KPDTAB:

        print(f"{key} -> Default = {KPDTAB[key]}")


# ============================================================
# PRINT ALA
# ============================================================

def print_ala():

    print_heading("ARGUMENT LIST ARRAY (ALA)")

    if len(ALA) == 0:

        print("ALA Empty")
        return

    for entry in ALA:

        print(f"{entry['formal']} -> {entry['actual']}")


# ============================================================
# PASS 2 : MACRO EXPANSION
# ============================================================

def pass2(program_lines):

    print_heading("PASS 2 : MACRO EXPANSION")

    i = 0

    while i < len(program_lines):

        line = program_lines[i].strip()

        # ----------------------------------------------------
        # Skip macro definitions
        # ----------------------------------------------------
        if line.lower() == "macro":

            i += 1

            while i < len(program_lines):

                if program_lines[i].strip().lower() == "mend":
                    break

                i += 1

        else:

            if line == "":

                i += 1
                continue

            parts = line.split()

            first_word = parts[0].lower()

            # ------------------------------------------------
            # Detect macro invocation
            # Example:
            # use SUM NUM1,NUM2
            # ------------------------------------------------
            if first_word == "use":

                # --------------------------------------------
                # Missing macro name
                # --------------------------------------------
                if len(parts) < 2:

                    print("ERROR: Macro name missing in use")
                    return False

                macro_name = parts[1]

                print(f"\nMacro Call Found : {macro_name}")

                # --------------------------------------------
                # Undefined macro
                # --------------------------------------------
                if macro_name not in MNT:

                    print(f"ERROR: Undefined Macro '{macro_name}'")
                    return False

                macro_info = MNT[macro_name]

                formal_params = macro_info["params"]

                actual_params = []

                # --------------------------------------------
                # Read actual arguments
                # --------------------------------------------
                if len(parts) > 2:

                    actual_params = parts[2].split(",")

                # --------------------------------------------
                # Parameter mismatch error
                # --------------------------------------------
                if len(formal_params) != len(actual_params):

                    print(
                        f"ERROR: Incorrect Parameters in '{macro_name}'"
                    )

                    return False

                # --------------------------------------------
                # Create parameter mapping
                # --------------------------------------------
                param_map = {}

                local_ala = []

                for j in range(len(formal_params)):

                    param_map[formal_params[j]] = actual_params[j]

                    # ========================================
                    # STORE IN ALA
                    # ========================================

                    ala_entry = {

                        "formal": formal_params[j],

                        "actual": actual_params[j]

                    }

                    local_ala.append(ala_entry)

                    ALA.append(ala_entry)

                print("Parameter Mapping :")

                for key in param_map:

                    print(f"{key} -> {param_map[key]}")

                # --------------------------------------------
                # Expand macro
                # --------------------------------------------
                mdt_ptr = macro_info["mdt_index"]

                while MDT[mdt_ptr].lower() != "mend":

                    expanded_line = MDT[mdt_ptr]

                    # ----------------------------------------
                    # Replace parameters
                    # ----------------------------------------
                    for key in param_map:

                        expanded_line = expanded_line.replace(
                            key,
                            param_map[key]
                        )

                    # ----------------------------------------
                    # Ignore local keyword in final output
                    # ----------------------------------------
                    if expanded_line.lower().startswith("local"):

                        mdt_ptr += 1
                        continue

                    # ----------------------------------------
                    # Exit handling
                    # ----------------------------------------
                    if expanded_line.lower() == "exit":

                        break

                    expanded_code.append(expanded_line)

                    mdt_ptr += 1

            else:

                # --------------------------------------------
                # Normal program line
                # --------------------------------------------
                expanded_code.append(line)

        i += 1

    return True


# ============================================================
# PRINT EXPANDED PROGRAM
# ============================================================

def print_expanded_program():

    print_heading("EXPANDED PROGRAM")

    for line in expanded_code:

        print(line)


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():

    print_heading("MINIMACRO TWO-PASS MACROPROCESSOR")

    print("""
Enter Program Line by Line

Type DONE to finish input
""")

    program = []

    # --------------------------------------------------------
    # Read Program
    # --------------------------------------------------------
    while True:

        line = input()

        if line.upper() == "DONE":

            break

        program.append(line)

    # --------------------------------------------------------
    # Execute Pass 1
    # --------------------------------------------------------
    success = pass1(program)

    if not success:

        print("\nProgram Terminated Due To Errors")
        return

    # --------------------------------------------------------
    # Print Tables
    # --------------------------------------------------------
    print_mnt()

    print_mdt()

    print_pntab()

    print_kpdtab()

    # --------------------------------------------------------
    # Execute Pass 2
    # --------------------------------------------------------
    success = pass2(program)

    if not success:

        print("\nProgram Terminated Due To Errors")
        return

    # --------------------------------------------------------
    # Print ALA
    # --------------------------------------------------------
    print_ala()

    # --------------------------------------------------------
    # Print Expanded Program
    # --------------------------------------------------------
    print_expanded_program()

    print_heading("PROGRAM EXECUTED SUCCESSFULLY")


# ============================================================
# DRIVER CODE
# ============================================================

# ============================================================
# FUNCTION FOR FASTAPI
# ============================================================

# ============================================================
# FUNCTION FOR FASTAPI
# ============================================================

def run_macro(code):

    global MNT
    global MDT
    global PNTAB
    global KPDTAB
    global ALA
    global expanded_code

    # --------------------------------------------------------
    # RESET TABLES
    # --------------------------------------------------------

    MNT = {}
    MDT = []

    PNTAB = {}
    KPDTAB = {}

    ALA = []

    expanded_code = []

    # --------------------------------------------------------
    # SPLIT INPUT CODE
    # --------------------------------------------------------

    program_lines = code.splitlines()

    # --------------------------------------------------------
    # RUN PASS 1
    # --------------------------------------------------------

    success = pass1(program_lines)

    if not success:

        return {

            "error": "Pass 1 Failed"
        }

    # --------------------------------------------------------
    # RUN PASS 2
    # --------------------------------------------------------

    success = pass2(program_lines)

    if not success:

        return {

            "error": "Pass 2 Failed"
        }

    # --------------------------------------------------------
    # RETURN ALL TABLES
    # --------------------------------------------------------

    return {

        "MNT": MNT,

        "MDT": MDT,

        "PNTAB": PNTAB,

        "KPDTAB": KPDTAB,

        "ALA": ALA,

        "expanded_code": expanded_code

    }


# ============================================================
# DRIVER CODE
# ============================================================

if __name__ == "__main__":

    main()