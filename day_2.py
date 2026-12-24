'''
tokens-->Tokens are the building blocks for a script..
keywords,literals,idendifiers,punctuators,varabiles,operators..

keywords--> keywords are the reserved words in python
there are 35 keywords in python,which have thier own meaning..
if,else,for,while,True,False,None etc...
all keywords are lowercase letters expect True,False,None..

Variables-->it is a storage placeholder. it is namedmemory location...
which holds the value
we can use underscore asa variable,we can start with uppercase,lowercase
but we cannot start with a number,symbols,we aslo cannot have spaces in between them

name = "Dinesh"
place = "visakhapatnam"
batch = "pfs-vsp-10"
age = 22
print(name)
print(age)
#print(place #it raises syntax error as we didn't close the brace
print(batch)
#print(bharat)#it raises name error as the name is not defined above 
#print(Place)#name error as we have given captial letter -->python is case sensitive
#1batch = 'pfs'#you cannot use numbers at first
#@name = 'dinesh'#you cannot use symbols
email_id='koladinesh20@gmail.com'#we use underscore to combine multiple words
print(email_id)
_='36'#we use underscore for temporary variable
print(_)
#True='45'#cannot use keywords as variable names 
print(True)

#multiassignmet of variables
a=10
a,b=15,'codegnan'
#print(a)
#print(b)
#a,b=18,30'ittd'#value error
a,b=b,a
#print(a)
#print(b);
#print a;
a,b,c,d=10,4.58,'CODEGNAN',True
print(a,b,c,d)
#a,b,c,d=0,4.5,'codegnan',true#raises name error
#print(d)

a,b,c = 'legend',0,9
print(a)
#identifiers-->Names given to the varibles,functions,classes,modules....
#they aslo follow the rules of varaibles...
#literals -- these are the constants assigned to a variables
name = 'legend'
age =22
price =88.1
validation = True
print (price)
print (type(price)) #returns the datatype of an object
print (type(validation))

#puncutaors --  they help us in storing the data--- (), {},[]
#()-- tupples
#[]-- lists
#{}-- distionaries and sets
#tokens
#operators --operators perform operations over operands
# * , -, /, **,%(modules),//

price = 1250
discount = 0.10
tax = 0.05
bill =  (price -(price*discount))
final_bill = bill + (bill*tax)
print (final_bill)

#datatypes -- built- in datatypes -- numeric datatypes,boolean datatype
#Non type , sequences (collections)-- strings, lists,tuples,sets,distionarie:
#(mapping)
#python by default allows type (implicit)
#integer -- fixed quantities 0-9 -- base10
#numeric -- int , float , complex
age = 22
print (type(age))

#float -- discount, price, measument, weight...
discount = 0.5
tempurature = 33.4
pressure = 1.56
rainfall = 12.5
print (rainfall)
print (type(rainfall))

#complex -- real and imaginary
# so i is not needed we use j
data = 2+3j
print (data)
print(type(data))

#boolean -- validations true/false
valid = True
print (valid)
print(type(valid))
'''
#Typecasting -- converting one type to another type
#int -- float , complex,bool
#every build-in datatype is a built-in function..
age = 9
b = float(age)
print (type(b))
c = float()
print(c)
d= complex(age) #converting to complex type...
print (d)
e = bool(age) #bool(anything) --True , bool(nothing)-- false
print(e)
print(type(e))
