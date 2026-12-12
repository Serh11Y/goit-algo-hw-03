from datetime import datetime


def get_days_from_today(input_date):
        formats = ['%Y-%m-%d', '%d.%m.%Y', '%d-%m-%Y', '%d/%m/%Y']
        for format in formats:
            try:
                datetime_object = datetime.strptime(input_date, format)
                today = datetime.today()
                delta = today - datetime_object
            except ValueError: pass
        try: 
            return int(delta.days)
        except UnboundLocalError:
            return print(f"Ой лишенько, щось не так.. {input_date} - тут щось наплутано")

input_date = input("Enter a date: ")

days_difference = get_days_from_today(input_date)
if days_difference is not None:
    print(f"The number of days from {input_date} to today is: {days_difference} days.")