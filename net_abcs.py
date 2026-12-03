from abc import ABC, abstractmethod  #core import for all exercises in 3.3.1 task set

#Definition of 3.3.1.1 exercise from DSA Coursework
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


#Definition of 3.3.1.2 exercise from DSA Coursework
from collections.abc import Sequence

class IValueObjectArray(Sequence):
    """ An abstract sequence that holds references to IValueObject objects."""


#Definition of 3.3.1.3 exercise from DSA Coursework
from collections.abc import Callable

class INeuron(Callable):

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the name of the neuron."""
        pass

    @property
    @abstractmethod
    def inputs(self) -> IValueObjectArray:
        """Return the input values of the neuron."""
        pass

    @property
    @abstractmethod
    def weights(self) -> IValueObjectArray:
        """Return the weights of the neuron."""
        pass

    @property
    @abstractmethod
    def bias(self) -> IValueObject:
        """Return the bias of the neuron."""
        pass

    @property
    @abstractmethod
    def activation_function(self) -> Callable[[float],float]:
        """ Return the activation function of the neuron."""
        pass

    @property
    @abstractmethod
    def output(self) -> IValueObject:
        """ Return the output of the neuron."""
        pass
