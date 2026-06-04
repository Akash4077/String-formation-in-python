#string formating in python
txt="for only {price:.2f}dollers!"
print(txt.format(price=1000))
print()

#example
letter="Hey my name is {0} and i am from {1}"
name="Akash"
country="India"
print(letter.format(name,country))