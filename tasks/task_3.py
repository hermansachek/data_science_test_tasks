from datetime import datetime

def days_difference(date1_str, date2_str):
    
    date1 = datetime.strptime(date1_str, "%Y-%m-%d")
    date2 = datetime.strptime(date2_str, "%Y-%m-%d")

    difference = date2 - date1

    days = abs(difference.days)

    print(days)