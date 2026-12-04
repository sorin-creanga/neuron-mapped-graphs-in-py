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


