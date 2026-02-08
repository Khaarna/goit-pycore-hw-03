from datetime import datetime

# Calculates the number of days between a given date and today's date.
def get_days_from_today(date):
    try:
        # Convert the date string to a datetime object
        given_date = datetime.strptime(date, '%Y-%m-%d').date()
        
        # Get today's date
        today = datetime.today().date()
        
        # Calculate the difference between dates
        difference = today - given_date
        
        # Return the difference in days
        return difference.days
    
    except ValueError as e:
        raise ValueError(f"Invalid date format. Expected format 'YYYY-MM-DD': {e}")