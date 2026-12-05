#Exercise 3.3.4.1
from activation_functions import identity
from net import Neuron, ValueObjectArray

entry_values = ValueObjectArray(0.0) # basic input value 

Neuron_3_3_4_1 = Neuron(entry_values,identity,"Neuron 3.3.4.1")

#Setting weights and bias
Neuron_3_3_4_1.weights[0]._value = 5.5
Neuron_3_3_4_1.bias._value = -1.5

#Test1
entry_values[0].value = 0.0
Neuron_3_3_4_1()

assert Neuron_3_3_4_1._output.value == -1.5 #TRUE

#Test2
entry_values[0].value = 5.5
Neuron_3_3_4_1()

assert Neuron_3_3_4_1.output._value == 28.75 #TRUE


#Test3
entry_values[0].value = 10.1
Neuron_3_3_4_1()

assert Neuron_3_3_4_1.output.value == 54.05 #TRUE