# ITCS102: Fundamentals of Computer Programming
# Final Project: Python Fundamentals - Interactive Menu Program
# Filename: menu_bunales.py
# Student: John Gabriel A. Buñales

import os
import sys
import time
import textwrap
import getpass

# Colors are enabled only when the terminal can support ANSI escape codes.
# This prevents escaped text from appearing as visible "[92m" text on
# terminals that do not render ANSI sequences.
def init_console():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    if os.name == "nt":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            handle = kernel32.GetStdHandle(-11)
            mode = ctypes.c_ulong()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                kernel32.SetConsoleMode(handle, mode.value | 0x0004)
        except Exception:
            pass


init_console()

ANSI_SUPPORTED = (
    sys.stdout.isatty()
    and os.environ.get("NO_COLOR") is None
    and os.environ.get("TERM") != "dumb"
)

GREEN = '\033[92m' if ANSI_SUPPORTED else ''
YELLOW = '\033[93m' if ANSI_SUPPORTED else ''
CYAN = '\033[96m' if ANSI_SUPPORTED else ''
RED = '\033[91m' if ANSI_SUPPORTED else ''
BOLD = '\033[1m' if ANSI_SUPPORTED else ''
RESET = '\033[0m' if ANSI_SUPPORTED else ''

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nPress Enter to continue...")

def show_header(title):
    print("\n" + "=" * 60)
    print(f" {title} ".center(60))
    print("=" * 60)

# FIXED BOX FUNCTION
def print_box(title, text):
    inner_width = 56
    print(f"\n{GREEN}┌─ {title} {'─' * (inner_width - len(title) - 1)}┐{RESET}")
    for line in textwrap.wrap(text, width=inner_width):
        print(f"{GREEN}│ {line.ljust(inner_width)} │{RESET}")
    print(f"{GREEN}└{'─' * (inner_width + 2)}┘{RESET}\n")

# ---------------------------------------------------------
# THE "TRY IT YOURSELF" CODE RUNNER 
# ---------------------------------------------------------
def try_yourself(topic_name, starter_code=""):
    clear_screen()
    show_header(f"TRY IT YOURSELF: {topic_name.upper()}")
    print(f"{GREEN}Enter Python code related to {topic_name}.{RESET}")
    print("Enter code at the >>> prompt. Type 'PLAY' on a new line to run it,")
    print("or 'EXIT' to go back.\n")
    
    if starter_code:
        print(f"{YELLOW}Here is an example to get you started:{RESET}")
        print(f"{CYAN}{starter_code}{RESET}")
        print(f"{YELLOW}(You can type your own code, or just type PLAY to run the example!){RESET}\n")

    lines = []
    while True:
        line = input("... " if lines else ">>> ")
        if line.strip().upper() == "EXIT": return
        if line.strip().upper() == "PLAY": break
        lines.append(line)
        
    if not lines and starter_code:
        lines = starter_code.split('\n')

    code = "\n".join(lines)
    if not code.strip():
        print(f"{YELLOW}No code entered.{RESET}"); pause(); return
        
    print(f"\n{GREEN}--- Your Output ---{RESET}")
    try:
        exec(code)
    except Exception as e:
        print(f"{RED}Oops, error in your code: {e}{RESET}")
    pause()

# ---------------------------------------------------------
# GENSHIN-STYLE INTRO
# ---------------------------------------------------------
def play_intro():
    clear_screen()
    print(CYAN + "=" * 60)
    print(" A NEW ADVENTURE BEGINS... ".center(60))
    print("=" * 60 + RESET)
    print(f"\n{YELLOW}Hey! Wait up!{RESET}")
    time.sleep(1)
    print("You don't look like you're from around here.")
    input(f"{CYAN}(Press Enter to nod...){RESET}")
    print(f"\n{YELLOW}Knew it. You've got that 'Traveler' look.{RESET}")
    time.sleep(1)
    print("I'll be your guide for this Python run. Let's get started!")
    time.sleep(1)
    name = input(f"\n{BOLD}What's your name, Traveler? {RESET}")
    if not name.strip(): name = "Traveler"
    print(f"\n{YELLOW}Nice. {name}, huh? Alright.{RESET}")
    time.sleep(1)
    rank = input(f"{BOLD}Adventurer Rank? (any number): {RESET}")
    if not rank.strip(): rank = "1"
    print(f"\n{GREEN}Rank {rank}? Not bad. You'll survive the code mines.{RESET}")
    time.sleep(1)
    print(f"\nBefore we start, pick the element that fits your personality:")
    print(f"  {RED}1. Pyro (Passionate){RESET}      {CYAN}2. Hydro (Adaptable){RESET}")
    print(f"  {GREEN}3. Anemo (Free-Spirited){RESET}  {YELLOW}4. Electro (Ambitious){RESET}")
    print(f"  {GREEN}5. Dendro (Curious){RESET}      {BOLD}6. Cryo (Calm){RESET}")
    print(f"  {YELLOW}7. Geo (Reliable){RESET}")
    choice = input(f"{BOLD}Your Vision (1-7): {RESET}")
    elements = {"1": "Pyro", "2": "Hydro", "3": "Anemo", "4": "Electro", "5": "Dendro", "6": "Cryo", "7": "Geo"}
    vision = elements.get(choice, "Anemo")
    print(f"\n{GREEN}A {vision} Vision! The world of code is waiting, {name}.{RESET}")
    time.sleep(2)
    clear_screen()

# =========================================================
# ORIGINAL ACTIVITIES (1-24)
# =========================================================
def act_1_2_4():
    clear_screen(); show_header("ACTIVITY 1, 2, 4: PRINT & ESCAPES")
    print("John Gabriel A. Buñales\nBachelor of Science in Information Technology\nhello world")
    print("\nYou must not give up and always stand up, Gab \n\t\t\t\t\tso you always keep going.")
    pause()

def act_3_variables():
    clear_screen(); show_header("ACTIVITY 3: VARIABLES")
    age, class_size, temp, username, is_rich = 15, 58, 38.2, "Rengar", False
    print(f"Integer: {age}, {class_size} | Float: {temp} | String: {username} | Boolean: {is_rich}")
    print(f"\nMy username is {username} and my age is {age}, My Size is {class_size}")
    pause()

def act_5_7_9():
    clear_screen(); show_header("ACTIVITY 5, 7, 9: OPERATORS")
    a, b = 7, 5
    print(f"Math: {a}+{b}={a+b} | {a}*{b}={a*b} | {a}%{b}={a%b}")
    print(f"Compare: {a}>{b} is {a>b} | {a}=={b} is {a==b}")
    try:
        total = 5
        total += float(input("Add a number: ")); total *= float(input("Multiply by: "))
        print(f"Dynamic Total: {total}")
    except: print("Invalid number.")
    pause()

def act_10_11_login():
    clear_screen(); show_header("ACTIVITY 10 & 11: LOGIN SYSTEMS")
    u = input("Username (user1): "); p = input("Password (Pogi123): ")
    if u == "user1" and p == "Pogi123": print(f"{GREEN}Login successful!{RESET}")
    else: print(f"{RED}Access denied.{RESET}")
    print("\n--- Secure Getpass Login ---")
    u2 = input("Username (GabrielB): "); p2 = getpass.getpass("Password (JohnGabriel123): ")
    if u2 == "GabrielB" and p2 == "JohnGabriel123": print(f"{GREEN}Secure Login successful!{RESET}")
    else: print(f"{RED}Access denied.{RESET}")
    pause()

def act_12_13_age_loan():
    clear_screen(); show_header("ACTIVITY 12 & 13: AGE & LOAN")
    try:
        age = int(input("Enter age: "))
        if 0 <= age <= 12: print("KID")
        elif 13 <= age <= 19: print("TEENAGER")
        else: print("ADULT")
        print("\n--- Loan Eligibility ---")
        score = int(input("Credit score: "))
        if score >= 750: print(f"{GREEN}Excellent! Rate: 4.5%{RESET}")
        elif score >= 600: print(f"{YELLOW}Approved. Rate: 8.0%{RESET}")
        else: print(f"{RED}Rejected.{RESET}")
    except: print("Invalid input.")
    pause()

def act_14_16_18():
    clear_screen(); show_header("ACTIVITY 14, 16, 18: LOOP PATTERNS")
    print("Countdown:", end=" ")
    for x in range(5, 0, -1): print(x, end=" ")
    print("\n\nParallelogram Pattern:")
    for x in range(4): print("  " + "* " * (x + 1))
    pause()

def act_19_20_while():
    clear_screen(); show_header("ACTIVITY 19 & 20: WHILE LOOP LOGIN")
    is_login = False; attempts = 1
    while not is_login:
        u = input("Username (Boss): "); p = getpass.getpass("Password (Boss123): ")
        if u == "Boss" and p == "Boss123":
            print(f"{GREEN}Login successful! Attempts: {attempts}{RESET}"); is_login = True
        else:
            print(f"{RED}Failed!{RESET}"); attempts += 1
            if attempts > 3: print("Too many attempts."); break
    pause()

def act_21_jeepney():
    clear_screen(); show_header("ACTIVITY 21: JEEPNEY SIMULATOR")
    passengers = []; SEATS = 6; FARE = 13; total = 0
    while True:
        print(f"\nPassengers: {passengers} | Seats: {len(passengers)}/{SEATS} | Fare: ₱{total}")
        print("1:Sakay  2:Priority  3:Para po!  4:Baba pinto  5:Baba harap  6:Exit")
        c = input("Choice: ")
        if c == "1" and len(passengers) < SEATS: passengers.append(input("Name: ")); total += FARE
        elif c == "2" and len(passengers) < SEATS: passengers.insert(0, input("Name: ")); total += FARE
        elif c == "3":
            n = input("Name: ")
            if n in passengers: passengers.remove(n); print(f"{n} got off.")
        elif c == "4" and passengers: print(f"{passengers.pop()} got off at door.")
        elif c == "5" and passengers: print(f"{passengers.pop(0)} got off at front.")
        elif c == "6": print(f"Final Fare: ₱{total}"); break
        else: print("Invalid or Full/Empty.")
    pause()

def act_15_17_lists():
    clear_screen(); show_header("ACTIVITY 15 & 17: LISTS")
    fruits = ["Lipute", "Longgan", "Duhat", "Atis"]
    fruits.append("Pinya"); fruits.insert(1, "Lansones")
    print(f"Full List: {fruits}")
    print(f"First 3: {fruits[0:3]} | Last: {fruits[-1]}")
    print(f"Popped: {fruits.pop()} | New List: {fruits}")
    pause()

def act_22_24_anime():
    clear_screen(); show_header("ACTIVITY 22 & 24: ANIME DATABASE")
    anime_db = {"One Piece": {"Luffy": "Captain", "Zoro": "Swordsman"}, "Naruto": {"Naruto": "Ninja", "Sasuke": "Uchiha"}}
    print("Database Traversal:")
    for title, chars in anime_db.items():
        print(f"\n{title}:")
        for name, role in chars.items(): print(f"  - {name}: {role}")
    search = input("\nSearch character: ")
    found = False
    for title, chars in anime_db.items():
        if search in chars: print(f"{GREEN}Found in {title}! Role: {chars[search]}{RESET}"); found = True
    if not found: print(f"{RED}Not found.{RESET}")
    pause()

def act_23_math():
    clear_screen(); show_header("ACTIVITY 23: MATH FUNCTIONS")
    def my_sum(n): return sum(range(1, n + 1))
    def my_fact(n): 
        f = 1
        for x in range(1, n + 1): f *= x
        return f
    print(f"Sum of 1 to 5: {my_sum(5)}")
    print(f"Factorial of 5: {my_fact(5)}")
    pause()

# =========================================================
# CORRECTED CODE CHALLENGES (1-9)
# =========================================================
def cc1_ascii():
    clear_screen(); show_header("CODE CHALLENGE 1: ASCII ART")
    phrase1 = "\t\t\t\t\t\t\t\t\t\t*\n\t\t\t\t\t\t\t\t\t*\t\t*\n\t\t\t\t\t\t\t\t*\t\t\t\t*\n\t\t\t\t\t\t\t*\t\t\t\t\t\t*\n\t\t\t\t\t\t      *   *  Hi, My Name is John Gabriel A. Buñales   *   *\n\t\t\t\t\t\t      *   *  \t\t   From BSIT-2C\t              *   *\n\t\t\t\t\t\t      *   *  \t\t\t\t\t      *   *\n\t\t\t\t\t\t      *   *    *    *     *    *     *     *    *     *   * \n\t\t\t\t\t\t      *   *    *    *     *    *     *     *    *     *   * "
    print(phrase1)
    pause()

def cc2_money():
    clear_screen(); show_header("CODE CHALLENGE 2: MONEY BREAKDOWN")
    try:
        money = eval(input("Enter Money to Deposit ---->>> "))
        print("============================ PH BANK DENOMINATION ============================= ")
        print(" MONEY TO DEPOSIT --------------->   ", money, "php")
        libo  = money // 1000; libo_sukli = money % 1000
        five_h = libo_sukli // 500; five_sukli = libo_sukli % 500
        two_h = five_sukli // 200; two_sukli = five_sukli % 200
        one_h = two_sukli // 100; one_h_sukli = two_sukli % 100
        fifty = one_h_sukli // 50; fifty_sukli = one_h_sukli % 50
        twenty = fifty_sukli // 20; twenty_sukli = fifty_sukli % 20
        ten = twenty_sukli // 10; ten_sukli = twenty_sukli % 10
        five = ten_sukli // 5; five_sukli2 = ten_sukli % 5
        one = five_sukli2
        print()
        print("\t1000 - ", libo)
        print("\t 500 - ", five_h)
        print("\t 200 - ", two_h)
        print("\t 100 - ", one_h)
        print("\t 50  - ", fifty)
        print("\t 20  - ", twenty)
        print("\t 10  - ", ten)
        print("\t 5   - ", five)
        print("\t 1   - ", one)
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}")
    pause()

def cc3_freight():
    clear_screen(); show_header("CODE CHALLENGE 3: FREIGHT CALCULATOR")
    try:
        name = input("What is your name ---->>> ")
        item = input("What type of item is this ---->>> ")
        isFragile = input("Is the item fragile (True/False) ---->>> ").lower() == 'true'
        weight = eval(input("Weight in kg ---->>> "))
        distance = eval(input("Distance in km ---->>> "))
        is_express = input("Is this express shipping (True/False) ---->>> ").lower() == 'true'
        is_international = input("Is this international shipping (True/False) ---->>> ").lower() == 'true'
        base_cost = (weight * 2.50) + (distance * 0.15)
        if weight <= 2.0 and distance <= 100 and is_express == False and is_international == False: total = 0.00; level = "Free Shipping"
        elif is_international == True and is_express == True: total = (base_cost * 1.40) + 50; level = "International Express"
        elif is_express == True or (is_international == True and weight > 20): total = (base_cost * 1.20) + 25; level = "Express or Heavy International"
        elif weight > 30 or distance > 1000: total = base_cost + 30; level = "Oversized"
        else: total = base_cost; level = "Standard Rate"
        print("\n============================ GLOBAL FREIGHT SHIPPING CALCULATOR ============================= ")
        print(f" NAME: {name} | ITEM: {item} | WEIGHT: {weight}kg | DISTANCE: {distance}km")
        print(f" PRICING TIER: {level} | TOTAL COST: php {total}")
        print("============================================================================================== ")
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}")
    pause()

def cc4_bank():
    clear_screen(); show_header("CODE CHALLENGE 4: BANK LOAN APPROVER")
    username = "GabrielB"; password = "JohnGabriel123"
    Username = input("Enter username: "); Password = input("Enter password: ")
    if Username == username and Password == password:
        print("\nUsername correct and password correct. Welcome!")
        try:
            First_Name = input("Enter first name: ")
            age = int(input("Enter age: "))
            is_employed = input("Are you employed? (True/False): ")
            credit_score = int(input("Enter credit score: "))
            annual_income = float(input("Enter annual income: "))
            base_rate = 0.0
            if age >= 21 and age <= 65 and is_employed == "True":
                print("Passed baseline eligibility")
                if credit_score >= 750:
                    base_rate = 4.5 if annual_income >= 100000 else 5.0
                elif 600 <= credit_score < 750: 
                    collateral_value = float(input("Enter collateral value: "))
                    if collateral_value >= 30000: base_rate = 7.0
                    elif annual_income < 40000: base_rate = 9.5
                    else: base_rate = 8.0
                else: print("Credit score is too low")
                if base_rate > 0:
                    print(f"Hi {First_Name}, your interest rate is: {base_rate}%")
            else: print("Rejected: Fails baseline criteria")
        except Exception as e: print(f"{RED}Error in input: {e}{RESET}")
    else: print("Access denied: Incorrect username or password")
    pause()

def cc5_triangles():
    clear_screen(); show_header("CODE CHALLENGE 5: TRIANGLES")
    for x in range(8, 1, -1):
        for y in range(1, x): print("*", end=" ")
        print()
    print("\n" + "="*24 + "\n")
    for a in range(1, 8):
        for b in range(1, a+1): print(a, end=" ")
        print()
    pause()

def cc6_x_pattern():
    clear_screen(); show_header("CODE CHALLENGE 6: X PATTERN")
    try:
        size = int(input(" Input size of X ---->"))
        print()
        for x in range(size):
            for y in range(size):
                if x + y == size - 1 or x == y : print("*", end = " ")
                else: print(" ", end= " ")
            print()
    except: print("Invalid size.")
    pause()

def cc7_num_range():
    clear_screen(); show_header("CODE CHALLENGE 7: NUMBER RANGE")
    num = 1 
    for x in range(5):
        for y in range(x+1):
            print(num, end = " ")
            num = num + 1
        print()
    pause()

def cc8_diamond():
    clear_screen(); show_header("CODE CHALLENGE 8: DIAMOND")
    n = 4
    for i in range(0,n):
        for j in range(0,n-i-1): print(end=" ")
        for j in range(0,i+1): print("* ",end="")
        print()
    for x in range(n-1,0,-1):
        for y in range(n,x,-1): print(end=" ")
        for y in range (0,x): print("* ",end="")
        print()
    pause()

def cc9_amortization_and_shapes():
    clear_screen(); show_header("CODE CHALLENGE 9: LOAN & SHAPES")
    try:
        print("--- TASK 1: Loan Amortization ---")
        amount = float(input("Enter the loan amount: ₱"))
        yr = int(input("Input years to pay --->"))
        months = yr * 12
        principle = amount / months
        rem_ballance = amount
        print(f"| Month | Payment\t\t| Interest\t| Principle\t\t| Balance\t\t|")
        for i in range(1, months + 1):
            rem_ballance -= principle
            interest = rem_ballance * 0.00256
            pay = principle + interest
            print(f"|   {i}\t| \t {round(pay, 2)}\t\t|\t {round(interest, 2)}\t|\t {round(principle, 2)}\t\t|\t {round(rem_ballance, 2)}\t\t|")
        
        print("\n\n" + "="*50)
        print("TASK #2: Hollow Triangle")
        n = 7
        for i in range(1, n + 1):
            if i == 1: print(" " * (n - i) + "*")
            elif i == n: print("*" * (2 * n - 1))
            else:
                inner_spaces = 2 * i - 3
                print(" " * (n - i) + "*" + " " * inner_spaces + "*")
                
        print("\n\nTASK #3: Z Pattern")
        n = 5
        for i in range(n):
            if i == 0 or i == n - 1: print("*" * n)
            else:
                spaces = n - 1 - i
                print(" " * spaces + "*")
    except Exception as e:
        print(f"{RED}Error: {e}{RESET}")
    pause()

# =========================================================
# SUBMENUS 
# =========================================================

def print_submenu():
    while True:
        clear_screen(); show_header("TOPIC 1: PRINT STATEMENTS")
        print_box("How I understand it:", "print() is how Python talks to us! It shows text on screen. I used \\n and \\t to make it look neat.")
        print(f" {CYAN}1.{RESET} Activity 1, 2, 4: Basic Print & Escapes")
        print(f" {CYAN}2.{RESET} Code Challenge 1: ASCII Art")
        print(f" {CYAN}3.{RESET} Try writing your own print code")
        print(f" {CYAN}0.{RESET} Back to Main Menu")
        c = input(f"\n{CYAN}Select: {RESET}")
        if c == '1': act_1_2_4()
        elif c == '2': cc1_ascii()
        elif c == '3': try_yourself("Print", 'print("Hello, Traveler!")\nprint("My name is [Your Name]")')
        elif c == '0': break

def variables_submenu():
    while True:
        clear_screen(); show_header("TOPIC 2: VARIABLES")
        print_box("How I understand it:", "Variables are named storage. Python figures out the type (int, float, string) automatically.")
        print(f" {CYAN}1.{RESET} Activity 3: Variable Types")
        print(f" {CYAN}2.{RESET} Try creating your own variables")
        print(f" {CYAN}0.{RESET} Back to Main Menu")
        c = input(f"\n{CYAN}Select: {RESET}")
        if c == '1': act_3_variables()
        elif c == '2': try_yourself("Variables", 'name = "Traveler"\nage = 20\nprint(f"My name is {name} and I am {age} years old.")')
        elif c == '0': break

def operators_submenu():
    while True:
        clear_screen(); show_header("TOPIC 3: OPERATORS")
        print_box("How I understand it:", "Operators do math or compare values. Modulus (%) gives the remainder.")
        print(f" {CYAN}1.{RESET} Activity 5, 7, 9: Math & Relational")
        print(f" {CYAN}2.{RESET} Code Challenge 2: Money Breakdown")
        print(f" {CYAN}3.{RESET} Try your own math operations")
        print(f" {CYAN}0.{RESET} Back to Main Menu")
        c = input(f"\n{CYAN}Select: {RESET}")
        if c == '1': act_5_7_9()
        elif c == '2': cc2_money()
        elif c == '3': try_yourself("Operators", 'a = 10\nb = 3\nprint(f"Sum: {a+b} | Remainder: {a%b}")')
        elif c == '0': break

def conditionals_submenu():
    while True:
        clear_screen(); show_header("TOPIC 4: CONDITIONALS")
        print_box("How I understand it:", "if/elif/else lets the program make decisions. It's like a flowchart.")
        print("1. Activity 10 & 11: Login Systems")
        print("2. Activity 12 & 13: Age & Loan")
        print("3. Code Challenge 3: Freight Calculator")
        print("4. Code Challenge 4: Bank Loan")
        print("5. Try writing your own if/else")
        print("0. Back to Main Menu")
        c = input("\nSelect an option (0-5): ").strip()
        if c == '1': act_10_11_login()
        elif c == '2': act_12_13_age_loan()
        elif c == '3': cc3_freight()
        elif c == '4': cc4_bank()
        elif c == '5': try_yourself("Conditionals", 'score = 85\nif score >= 75:\n    print("Passed!")\nelse:\n    print("Failed.")')
        elif c == '0': break
        else:
            print(f"{RED}Invalid choice. Enter a number from 0 to 5.{RESET}")
            pause()

def loops_submenu():
    while True:
        clear_screen(); show_header("TOPIC 5: LOOPS")
        print_box("How I understand it:", "for loops run a set number of times. while loops run until a condition is false.")
        print("1. Activity 14, 16, 18: Loop Patterns")
        print("2. Activity 19 & 20: While Loop Login")
        print("3. Activity 21: Jeepney Simulator")
        print("4. Code Challenge 5: Triangles")
        print("5. Code Challenge 6: X Pattern")
        print("6. Code Challenge 7: Number Range")
        print("7. Code Challenge 8: Diamond")
        print("8. Code Challenge 9: Loan & Shapes")
        print("9. Try writing your own loop")
        print("0. Back to Main Menu")
        c = input("\nSelect an option (0-9): ").strip()
        if c == '1': act_14_16_18()
        elif c == '2': act_19_20_while()
        elif c == '3': act_21_jeepney()
        elif c == '4': cc5_triangles()
        elif c == '5': cc6_x_pattern()
        elif c == '6': cc7_num_range()
        elif c == '7': cc8_diamond()
        elif c == '8': cc9_amortization_and_shapes()
        elif c == '9': try_yourself("Loops", 'for i in range(1, 6):\n    print("Loop number:", i)')
        elif c == '0': break
        else:
            print(f"{RED}Invalid choice. Enter a number from 0 to 9.{RESET}")
            pause()

def lists_submenu():
    while True:
        clear_screen(); show_header("TOPIC 6: LISTS")
        print_box("How I understand it:", "Lists hold multiple items in order. We can add, remove, or slice them.")
        print(f" {CYAN}1.{RESET} Activity 15 & 17: List Operations")
        print(f" {CYAN}2.{RESET} Try manipulating your own list")
        print(f" {CYAN}0.{RESET} Back to Main Menu")
        c = input(f"\n{CYAN}Select: {RESET}")
        if c == '1': act_15_17_lists()
        elif c == '2': try_yourself("Lists", 'fruits = ["Apple", "Banana"]\nfruits.append("Cherry")\nprint(fruits)')
        elif c == '0': break

def functions_submenu():
    while True:
        clear_screen(); show_header("TOPIC 7: FUNCTIONS & DICTS")
        print_box("How I understand it:", "Functions let you reuse code. Dictionaries store data in key-value pairs.")
        print(f" {CYAN}1.{RESET} Activity 22 & 24: Anime Database")
        print(f" {CYAN}2.{RESET} Activity 23: Math Functions")
        print(f" {CYAN}3.{RESET} Try creating your own function")
        print(f" {CYAN}0.{RESET} Back to Main Menu")
        c = input(f"\n{CYAN}Select: {RESET}")
        if c == '1': act_22_24_anime()
        elif c == '2': act_23_math()
        elif c == '3': try_yourself("Functions", 'def greet(name):\n    return f"Hello, {name}!"\nprint(greet("Traveler"))')
        elif c == '0': break

# ---------------------------------------------------------
# MAIN MENU
# ---------------------------------------------------------
def main_menu():
    while True:
        clear_screen()
        print(CYAN + "=" * 60)
        print(" ITCS102: PYTHON FUNDAMENTALS MENU ".center(60))
        print(" Student: John Gabriel A. Buñales ".center(60))
        print("=" * 60 + RESET)
        
        print(f"\n{BOLD}What would you like to explore, Traveler?{RESET}\n")
        print("1. Print Statements")
        print("2. Variables & Data Types")
        print("3. Operators")
        print("4. Conditional Statements")
        print("5. Loops (Iteration)")
        print("6. Lists")
        print("7. Functions & Dictionaries")
        print("0. Exit Program")
        
        choice = input(f"\n{CYAN}Select an option (0-7): {RESET}")
        
        if choice == '1': print_submenu()
        elif choice == '2': variables_submenu()
        elif choice == '3': operators_submenu()
        elif choice == '4': conditionals_submenu()
        elif choice == '5': loops_submenu()
        elif choice == '6': lists_submenu()
        elif choice == '7': functions_submenu()
        elif choice == '0':
            clear_screen()
            print("\n" + "=" * 60)
            print(" Thanks for using my Menu.py! ".center(60))
            print(" See you around, Traveler! ".center(60))
            print("=" * 60 + "\n")
            break
        else:
            print(f"{RED}Invalid choice. Please enter a number from 0 to 7.{RESET}")
            pause()

# Run the program
if __name__ == "__main__":
    if os.name == 'nt':
        os.system('color')
    play_intro()
    main_menu()