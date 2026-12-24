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
'''
a,b,c = 'legend',0,9
print(a)
#identifiers-->Names given to the varibles,functions,classes,modules....
#they aslo follow the rules of varaibles...
