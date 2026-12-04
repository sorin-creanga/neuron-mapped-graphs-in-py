#Exercise 3.3.2.1 that also tests
from net_abcs import IValueObject

"""A concrete value object that holds a float and the parent reference."""

class ValueObject(IValueObject):
        def __init__ (self, parent:object = None, value:float=0.0):
            if not isinstance(value, float):
                raise TypeError ("Value must be of type float")
            self._parent = parent
            self._value = value

        @property
        def parent(self) -> object:
            #Return the parent
            return self._parent
        
        @property
        def value(self) -> float:
            # Return the value
            return self._value


        @value.setter
        def value(self, value:float) -> None:
            # Set the value
            if not isinstance(value, float):
                raise TypeError ("Value must be of type float")
            self._value = value


#test = ValueObject()
#print(test._parent,test._value) # test case for NONE and 0.0


# Exercise 3.3.2.2

from net_abcs import IValueObject, IValueObjectArray

class ValueObjectArray(IValueObjectArray):
    """Stores a collection of ValueObjects."""
    def __init__(self, *value:float):
        """
        Create the array with ValueObject objects or float values.
        IValueObjects are converted directly, while floats are converted into parent=None and value = float.
        """
        values_holder = []
        for i in value:
            if isinstance(i, IValueObject):
                values_holder.append(i)
            elif isinstance(i,float):
                values_holder.append(ValueObject(self,i))
            else:
                raise TypeError ("Items must be ValueObjects or floats")
        
        self._value = values_holder

    def __len__(self) -> int: 
        #Returns the number of VaLueObjects in the array
         return len(self._value)

    def __getitem__ (self, index:int) -> IValueObject:
        #Returns the index / position of the value in the array
        return self._value[index]



#tests
"""test = ValueObjectArray(1.5, 2.0, 3.0)
print(test[-1])
print(test[-1].value) # returns 3.0"""