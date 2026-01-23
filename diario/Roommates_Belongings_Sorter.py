# Roommate's Belongings Sorter

# Desafío

# Fácil
# Write a function sort_roommate_item that takes item_name, condition, item_type and returns a dictionary with the keep/discard decision and reason.

# The function helps you decide whether to keep or discard your messy roommate's belongings based on their condition and type.

# Conditions:

# Keep if condition is "clean"
# Keep if item_type is "electronics" and condition is not "broken"
# Keep if item_type is "book" and condition is not "moldy"
# Discard everything else
# Parameters:

# item_name (str): Name of the item
# condition (str): Current condition ("clean", "dirty", "stained", "broken", "moldy")
# item_type (str): Type of item ("clothing", "electronics", "book")
# Returns: Dictionary with decision and reason. Format: {"decision": "keep", "reason": "item is clean"}

# laptop
# clean
# electronics

# {'decision': 'keep', 'reason': 'item is clean'}

def sort_roommate_item(item_name, condition, item_type):
    if condition == "clean":
        return {"decision": "keep", "reason": "item is clean"}
    elif item_type == "electronics" and condition != "broken":
        return {"decision": "keep", "reason": "electronics in working condition"}
    elif item_type == "book" and condition != "moldy":
        return {"decision": "keep", "reason": "book is readable"}
    else:
        return {"decision": "discard", "reason": "item does not meet keep criteria"}


print(sort_roommate_item("laptop", "clean", "electronics"))
