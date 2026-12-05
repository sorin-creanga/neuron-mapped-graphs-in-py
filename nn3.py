#Exercise 3.3.4.3

from activation_functions import binary_step
from net import Neuron, ValueObjectArray


test_values = ValueObjectArray(0.0,0.0)

Neuron_3_3_4_3 = Neuron(test_values,binary_step,"Neuron_3_3_4_£")

#TEST 1
test_values[0].value=0.0 # If these values are swapped the output will be the same hence only 3 test variants are necessary
test_values[1].value=1.0

Neuron_3_3_4_3.weights[0].value=1.0
Neuron_3_3_4_3.weights[1].value = 1.0
Neuron_3_3_4_3.bias.value = -0.5

Neuron_3_3_4_3()

assert Neuron_3_3_4_3.output.value == 1.0 # TRUE

#Test 2
test_values[0].value=0.0
test_values[1].value=0.0

Neuron_3_3_4_3.weights[0].value=1.0
Neuron_3_3_4_3.weights[1].value = 1.0
Neuron_3_3_4_3.bias.value = -0.5
Neuron_3_3_4_3()

#assert Neuron_3_3_4_3.output._value == 1.0 # FALSE - AssertError - binary_step result 0.0


#Test 3
test_values[0].value=1.0
test_values[1].value=1.0

Neuron_3_3_4_3.weights[0].value=1.0
Neuron_3_3_4_3.weights[1].value = 1.0
Neuron_3_3_4_3.bias.value = -0.5
Neuron_3_3_4_3()

assert Neuron_3_3_4_3.output.value == 1.0 # TRUE
