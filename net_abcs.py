from abc import ABC, abstractmethod

class IValueObject(ABC):


    @property
    @abstractmethod
    def parent(self) -> object:
        """Return the parent object of the value object."""
        pass


    @property
    @abstractmethod
    def value(self) -> float:
        """Return a floating type value of the object."""
        pass


    @value.setter
    @abstractmethod 
    def value(self, value: float) -> None:
        """Set the value of the object to a floating type value and return nothing."""
        pass


#print(IValueObject.__abstractmethods__) --> tests @properties in  IValueObject; returns a set of the abstract methods.