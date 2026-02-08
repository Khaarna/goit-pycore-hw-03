import re

# Normalize phone numbers for SMS campaigns
def normalize_phone(phone_number):
    # Remove all characters except digits and '+'
    cleaned_number = re.sub(r'[^\d+]', '', phone_number)
    
    # If the number already starts with '+', return it as is
    if cleaned_number.startswith('+'):
        return cleaned_number
    # If the number starts with '380', add only '+'
    elif cleaned_number.startswith('380'):
        return '+' + cleaned_number
    # In other cases, add '+38'
    else:
        return '+38' + cleaned_number

# Example
raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Normalized phone numbers for SMS campaigns:", sanitized_numbers)