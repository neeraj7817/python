s = input ("enter a string:")
d={}
for ch in s:
	d[ch] = d.get(ch,0) + 1
	
	print(d)
