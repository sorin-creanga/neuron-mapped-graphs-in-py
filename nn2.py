#Exercise 3.3.4.2
from activation_functions import binary_step
from net import Neuron, ValueObjectArray

#Code implementation of a single-neuron Not gate using binary step activation function.

basic_values = ValueObjectArray(0.0)

Neuron_3_3_4_2= Neuron(basic_values,binary_step, "Neuron_3_3_4_2")

#Test 1 for 0.0 outcome
basic_values[0].value = 0.0
Neuron_3_3_4_2.weights[0].value = -1.0
Neuron_3_3_4_2.bias.value = 0.5

Neuron_3_3_4_2()

assert Neuron_3_3_4_2.output.value == 1.0 #TRUE, doesn't fail because neuron's.output.value==1.0

#Test 2 for 1.0 outcome
basic_values[0].value = 1.0

Neuron_3_3_4_2()

assert Neuron_3_3_4_2.output.value == 0.0 #TRUE, doesn't fail because neuron's.output.value==1.0
