from datetime import datetime

def calculate_age(birthdate_str, future_date_str):
    try:
        # Parse dates
        birthdate = datetime.strptime(birthdate_str, "%Y-%m-%d")
        future_date = datetime.strptime(future_date_str, "%Y-%m-%d")

        # Calculate difference
        age = future_date - birthdate
        years = age.days // 365
        days = age.days % 365

        return f"Age: {years} years, {days} days"
    except ValueError:
        return "❌ Please enter valid dates in YYYY-MM-DD format."

# --- Run Program ---
birthdate_input = input("Enter your Date of Birth (YYYY-MM-DD): ")
future_date_input = input("Enter the date to calculate age at (YYYY-MM-DD): ")

print(calculate_age(birthdate_input, future_date_input))
