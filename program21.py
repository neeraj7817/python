word = input("enter words:").split()

print("length of longest word:", len(max(word, key=len)))
