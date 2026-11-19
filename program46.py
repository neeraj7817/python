import armstrong

a = int(input("Enter lower limit: "))
b = int(input("Enter upper limit: "))

for i in range(a, b+1):
    if armstrong.armstrong(i):
        print(i)
