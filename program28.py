start=int(input("enter starting numbers:"))

end = int(input("enter ending number:"))
for n in range (max(start,1000),min(end,9999)):
	
		if all (int (d) % 2 == 0 for d in str(n)):
			root = int(n**0.5)
			if root*root == n:
			   print(n)
	
