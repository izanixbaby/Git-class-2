# * Define a function name it as date_finder
# * It takes 3 parameter year, month, day 
# * Use datetime  library
# * Return the day as output


import datetime

def date_finder(y,m,d):

    
    date_obj = datetime.date(y, m, d)
    return date_obj.strftime("%A")

print(date_finder(1985,4,4))
