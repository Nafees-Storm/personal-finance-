from datetime import datetime

date_format = "%d-%m-%Y"

CATEGORIES = {"I":"Income", "E": "Expense"}

def get_date(prompt, allow_default=False):
    
    data_Str = input(prompt)

    if allow_default and not data_Str:
        return datetime.today().strftime(date_format)
    
    try :
        valid_date = datetime.strptime(data_Str, date_format)
        return valid_date.strftime(date_format)
    except ValueError:
        print("Invalid date format please enter date in DD-MM-YYYY format.")
        return get_date(prompt, allow_default)
    

def get_amount():
    try :
        amount = float(input("Enter the amount:"))
        if amount <= 0:
            raise ValueError("Enter non-negative and non-zero amount")
        return amount
    except ValueError as e:
        print(e)
        return get_amount()

def get_category():
    
    category = input ("Enter the category ('I' for Income, 'E' for Expense):").upper()
    if category in CATEGORIES:
        return CATEGORIES[category]
    
    print ("Invalid category. Please enter 'I' for Income or 'E' for Expense.")
    return get_category()

def get_description():
    return input("Enter a description for the transaction (optional):")

    