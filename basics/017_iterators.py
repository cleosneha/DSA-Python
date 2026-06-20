# An iterator is an object that contains a countable number of values.

# An iterator is an object that can be iterated upon, meaning that you can traverse through all the values.

# Technically, in Python, an iterator is an object which implements the iterator protocol, which consist of the methods __iter__() and __next__().

# Lists, tuples, dictionaries, and sets are all iterable objects. They are iterable containers which you can get an iterator from.

# All these objects have a iter() method which is used to get an iterator:

mytuple = ("Apple" , "Banana" , "Mango")
myiter = iter(mytuple)

print(*myiter) # to print the entire iterable

mytuple = ("Apple", "Banana" , "Mango")

myiter = iter(mytuple)

print(next(myiter))
print(next(myiter))
print(next(myiter))
# print(next(myiter)) # will throw stoiteration error

# string is also iterable object
string = "Apple"
myiter = iter(string)
print(*string)

# looping through iterator
# The for loop actually creates an iterator object and executes the next() method for each loop.
list1 = ["Apple" , "Banana" , "Mango"]

for i in list1:
    print(i)
    
# Creating an iterator
# To create an object/class as an iterator you have to implement the methods __iter__() and __next__() to your object.

# The __iter__() method acts similar, you can do operations (initializing etc.), but must always return the iterator object itself.

# The __next__() method also allows you to do operations, and must return the next item in the sequence.

class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self

  def __next__(self):
    x = self.a
    self.a += 1
    return x

myclass = MyNumbers()
myiter = iter(myclass)
# print(*myiter) will be in infinite loop as multiple next statements will be executed without stop iteration condition in __next__
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))

class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self
    
    def __next__(self):
        if self.a <= 20:
            x=self.a
            self.a +=1
            return x
        else:
            raise StopIteration
        
mynumbers = MyNumbers()
myiter = iter(mynumbers)
print(*myiter)
        