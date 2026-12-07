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


#===================================================================================================================================================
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

#=======================================================================================================================================================
#EXERCISE 3.3.3.1
from net_abcs import INeuron, IValueObjectArray, IValueObject
from collections.abc import Callable

class Neuron (INeuron):
    

    def __init__ (self, inputs:IValueObjectArray, activation_functions: Callable[[float],float], name: str):
        """Creates a neuron with its inputs,activation_functions and name.

        Inputs zero-weighted values matching the length of values, along with zero bias and output."""

        self._inputs = inputs
        self._activation_function = activation_functions
        self._weights = ValueObjectArray(*([0.0]*len(inputs)))
        self._name = name
        self._bias= ValueObject()
        self._output = ValueObject(self) #value 0.0 by default

    

    def __call__(self):
        """Calculates and stores the neuron's outputs."""

        total_sum = self._bias._value
        for i,j in zip(self._inputs,self._weights):# zip() multiplies values between 2 lists/arrays based of index values
            total_sum = i.value*j.value +total_sum
        
        self._output._value = self._activation_function(total_sum)

    @property
    def name(self) -> str:
        #Returns Neuron's name
        return self._name
    
    @property
    def bias(self) -> IValueObject:
        #Returns the neuron's bias value
        return self._bias
    
    @property
    def activation_function(self) -> Callable[[float], float]:
        #Returns the neuron's activation function
        return self._activation_function

    @property
    def output(self) -> IValueObject:
        #Returns neuron's output value
        return self._output
    
    @property
    def inputs(self) ->IValueObjectArray:
        #Return's neuron's inputs
        return self._inputs
    
    @property
    def weights(self) -> IValueObjectArray:
        return self._weights




#===============================================================================================================================================
#Exercise 3.3.7



def deduce_neuron_invocation_order(param_input:ValueObjectArray, param_output:ValueObjectArray) ->list[INeuron]:

    """Deduce the order in which the neurons are are invoked."""

    result= [] # the order of how the neurons should be called

    visited_neurons = []

    last_neurons = [] # neuron objects that produce the final output

    for i in param_output:
        if i.parent not in visited_neurons: #helps avoid duplicated result for last neuron
            last_neurons.append(i.parent)
            visited_neurons.append(i.parent)
    
    #Walking backwards via the network and till reaching the initial outputs
    while last_neurons:
        previous_neurons = [] 

        for j_neuron in last_neurons:
            for k_neuron in j_neuron.inputs:

                if any(k_neuron is initial_param for initial_param in param_input): # stop if initial output reached and find its parent
                    continue
                
                a = k_neuron.parent

                if a not in visited_neurons: # checking for not visiting the same neuron twice
                        visited_neurons.append(a)
                        previous_neurons.append(a)         
            last_neurons = previous_neurons
    
    result = visited_neurons[::-1] # reversing the order to get the right invocation order

    return result
