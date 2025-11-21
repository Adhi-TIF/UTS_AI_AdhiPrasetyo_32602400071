# ----------------------------
# FUZZY TIP CALCULATOR (PYTHON)
# ----------------------------

# 1. Membership Functions
def service_poor(x):
    if x <= 0:
        return 1
    elif 0 < x < 5:
        return (5 - x) / 5
    else:
        return 0

def service_excellent(x):
    if x <= 5:
        return 0
    elif 5 < x < 10:
        return (x - 5) / 5
    else:
        return 1

def food_bad(x):
    if x <= 0:
        return 1
    elif 0 < x < 5:
        return (5 - x) / 5
    else:
        return 0

def food_good(x):
    if x <= 5:
        return 0
    elif 5 < x < 10:
        return (x - 5) / 5
    else:
        return 1

# 2. Fuzzy Rules
# Low = 5%, High = 15%
TIP_LOW = 5
TIP_HIGH = 15

def fuzzy_tip(food, service):

    # --- Fuzzification ---
    s_poor = service_poor(service)
    s_excellent = service_excellent(service)
    f_bad = food_bad(food)
    f_good = food_good(food)

    print("Derajat keanggotaan:")
    print(f"  Service Poor      : {s_poor:.4f}")
    print(f"  Service Excellent : {s_excellent:.4f}")
    print(f"  Food Bad          : {f_bad:.4f}")
    print(f"  Food Good         : {f_good:.4f}\n")

    # --- Rule Evaluation ---
    # Rule 1: IF Service Poor OR Food Bad THEN Tip Low
    rule1 = max(s_poor, f_bad)

    # Rule 2: IF Service Excellent AND Food Good THEN Tip High
    rule2 = min(s_excellent, f_good)

    print("Firing strength rules:")
    print(f"  Rule 1 (Low)  : {rule1:.4f}")
    print(f"  Rule 2 (High) : {rule2:.4f}\n")

    # --- Defuzzification (Weighted Average) ---
    numerator = (rule1 * TIP_LOW) + (rule2 * TIP_HIGH)
    denominator = rule1 + rule2

    if denominator == 0:
        return 0

    tip_value = numerator / denominator
    return tip_value


# 3. Run the Example
food_input = 7
service_input = 3

result = fuzzy_tip(food_input, service_input)
print(f"Hasil Tip = {result:.4f}%")
