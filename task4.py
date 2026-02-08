from datetime import datetime, timedelta

# Get upcoming Birthdays within the next 7 days (including today)
def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming_birthdays = []
    
    for user in users:
        # Convert birthday string to date object
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        
        # Calculate birthday for this year
        birthday_this_year = birthday.replace(year=today.year)
        
        # If birthday already passed this year, consider next year
        upcoming_birthday = birthday_this_year if birthday_this_year >= today else birthday_this_year.replace(year=today.year + 1)

        # Calculate days until birthday
        days_until_birthday = (upcoming_birthday - today).days
        
        # Check if birthday is within the next 7 days
        if 0 <= days_until_birthday <= 7:           
            # Check if birthday falls on a weekend
            if upcoming_birthday.weekday() == 5:  # Saturday
                congratulation_date = upcoming_birthday + timedelta(days=2)
            elif upcoming_birthday.weekday() == 6:  # Sunday
                congratulation_date = upcoming_birthday + timedelta(days=1)
            else:
                congratulation_date = upcoming_birthday
            
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })
    
    return upcoming_birthdays

# Example
users = [
    {"name": "John Doe", "birthday": "1985.02.11"},
    {"name": "Jane Smith", "birthday": "1990.02.14"}
]
upcoming_birthdays = get_upcoming_birthdays(users)
print("Congratulations list for this week:", upcoming_birthdays)