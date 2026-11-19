import calendar 
def leap_year(year):
	if calendar.isleap(year):
		print("leap year")
	else:
		print("not a leap year")
y=int(input("enter year: "))
leap_year(y)
