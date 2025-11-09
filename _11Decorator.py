import time

def timer(func):
    def wrapper(*args, **kwargs):
#  These allow your wrapper to accept any number of arguments and keyword arguments.
# *args → collects all positional arguments into a tuple
# Example: example_function(2) → args = (2,)

# **kwargs → collects all keyword arguments into a dictionary
# Example: func(a=5, b=6) → kwargs = {'a':5, 'b':6}        
        start = time.time()
        print(start)
        result = func(*args, **kwargs)
        end = time.time()
        print(end)
        print(f"{func.__name__} ran in {end-start}")
# Here f is formateed-String 
        return result
    return wrapper  #this wrapper is returned for the decorator function.

@timer   # this is equivalent to example_function = timer(example_function)      #here we have added the timer as decorator to the function.
def example_function(n):
    time.sleep(n)

# example_function(2)


# Example 2:- 

def Debug(func):
    def wrapper(*args, **kwargs):
        args_value = ', '.join(str(arg) for arg in args)
        kwargs_value = ', '.join(f"{k}={v}" for k,v in kwargs.items())
        print(f"Calling: {func.__name__} with args {args_value} and kwargs {kwargs_value}")
        return func(*args, **kwargs)
                
    return wrapper

@Debug
def Hello():
    # print("Hello")
    pass
@Debug
def Greet(name,greeting="Hello"):
    # print(f"{greeting}, {name}!")
    pass
    # print(f"{greeting}, {name}!")

# Hello()

# Greet("Chai", greeting="Hanji")    


# ------------------------------------------------


def cache(func):
    cache_value = {}
    print(cache_value)
    def wrapper(*args):
        if args in cache_value:
            return cache_value[args]
        
        result = func(*args)
        cache_value[args] = result
        return result
    return wrapper




@cache
def long_running(a,b):
    time.sleep(4)
    return a+b

print(long_running(2,3))
print(long_running(3,5))