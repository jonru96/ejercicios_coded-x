import bday_messages_modules, datetime
date = datetime.date.today()
print(date)
next_birthday = datetime.date(2027, 1, 16)
time_difference = next_birthday - date

days_away = time_difference.days
if next_birthday == days_away:
    from bday_messages_modules import random_message
    print(random_message)
    print('Happy Birthday! 🎉')
else:
    print(f'My next birthday is {days_away} days away!')


