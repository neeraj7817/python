class Time:
    def __init__(self, h, m, s):
        self.__hour = h
        self.__minute = m
        self.__second = s

    def __add__(self, other):
        s = self.__second + other.__second
        m = self.__minute + other.__minute + s // 60
        h = self.__hour + other.__hour + m // 60

        return Time(h, m % 60, s % 60)

    def display(self):
        print(self.__hour, ":", self.__minute, ":", self.__second)


h1 = int(input("Enter hour 1: "))
m1 = int(input("Enter minute 1: "))
s1 = int(input("Enter second 1: "))

h2 = int(input("Enter hour 2: "))
m2 = int(input("Enter minute 2: "))
s2 = int(input("Enter second 2: "))

t1 = Time(h1, m1, s1)
t2 = Time(h2, m2, s2)

t3 = t1 + t2

print("Sum of two times:")
t3.display()
