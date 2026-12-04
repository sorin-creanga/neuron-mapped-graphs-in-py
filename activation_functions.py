#Exercise 3.3.3.2 
def identity(param:float) -> float: 
    #Returns the same thing. Takes a float parameter and returns a float.
    return param

def binary_step(param:float) ->float:
    #Returns 0.0 for inputs below 0 and 1.0 otherwise.
    if param<0:
        return 0.0
    else:
        return 1.0