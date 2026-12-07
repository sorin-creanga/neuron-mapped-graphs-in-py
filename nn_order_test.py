#Exercise 3.3.5
from activation_functions import binary_step
from net import Neuron, ValueObjectArray

weight_value, bias_value = 0.0,0.1 #initial weights and biases for Neuron A


def get_first_test_network() -> tuple[ValueObjectArray,ValueObjectArray]: #returns a tuple of ValueObjectArrays

    """
    The function below builts the architecture of the test network and returns its inputs and outputs arrays.
    """

    input_value_A = ValueObjectArray(0.0) #initiasing ValueObjectArray

    Neuron_A = Neuron(input_value_A,binary_step, "Neuron A")
    Neuron_A.weights[0].value, Neuron_A.bias.value = weight_value, bias_value


    input_value_B = ValueObjectArray(Neuron_A.output)
    Neuron_B = Neuron(input_value_B, binary_step, "Neuron B")

    input_value_C = ValueObjectArray(Neuron_A.output)
    Neuron_C = Neuron(input_value_C, binary_step, "Neuron C")

    input_value_D = ValueObjectArray(Neuron_A.output)
    Neuron_D = Neuron(input_value_D, binary_step, "Neuron D")

    input_value_E = ValueObjectArray(Neuron_A.output)
    Neuron_E = Neuron(input_value_E, binary_step, "Neuron E")

    input_value_F = ValueObjectArray( # The F Neuron collects all output results, except A, and runs the calculation
        Neuron_B.output,
        Neuron_C.output,
        Neuron_D.output,
        Neuron_E.output
    )

    Neuron_F = Neuron(input_value_F,binary_step, "Neuron F")

    return input_value_A, ValueObjectArray(Neuron_F.output)
    
#==========================================================================================================================================
#Exercise 3.3.6

weight_value, bias_value = 0.5,0.1
def get_second_test_network(input_initial_values:float) -> tuple[ValueObjectArray, ValueObjectArray]:

    """
    Constructs the second larger test neural network.

    The network contains nine neurons connected to the diagram in coursework requirement 3.3.6.

    The function returns a tuple from the initial starting values and the ValueObjectArray with the last Neuron's output.
    """

    input_starting_values = ValueObjectArray(input_initial_values)

    starting_neurons = ["A","B","C"]
    starting_neurons_outputs=[]

    for neuron in starting_neurons: # calulate the neuron() for the first 3 neurons connected to the input
        neuron = Neuron(input_starting_values,binary_step, f"Neuron {neuron}")
        neuron.weights[0].value, neuron.bias.value = weight_value, bias_value
        starting_neurons_outputs.append(neuron.output) #add all outputs to an empty list

    #Create each neuron depending on its connection
    input_value_D = ValueObjectArray(input_starting_values[0], starting_neurons_outputs[1]) # one of the inputs dirrectly connected to the original input
    Neuron_D = Neuron(input_value_D, binary_step, "Neuron D")

    input_value_E = ValueObjectArray(starting_neurons_outputs[1])
    Neuron_E = Neuron(input_value_E,binary_step, "Neuron E")

    input_value_F = ValueObjectArray(starting_neurons_outputs[1])
    Neuron_F = Neuron(input_value_F,binary_step, "Neuron F")

    input_value_H= ValueObjectArray(Neuron_E.output, Neuron_F.output)
    Neuron_H = Neuron(input_value_H,binary_step, "Neuron H")

    input_value_G = ValueObjectArray(starting_neurons_outputs[0])
    Neuron_G = Neuron(input_value_G, binary_step,"Neuron G")

    input_neuron_I = ValueObjectArray(
        starting_neurons_outputs[2],
        Neuron_D.output,
        Neuron_G.output,
        Neuron_H.output
    )
    Neuron_I = Neuron(input_neuron_I, binary_step, "Neuron I")

    return input_starting_values, ValueObjectArray(Neuron_I.output)



#===================================================================================================================================
# Tests from Exercise 3.3.7

from net import deduce_neuron_invocation_order
    
# Test network 1
first_input, first_output = get_first_test_network()
first_order = deduce_neuron_invocation_order(first_input, first_output)

print("Network 1:") # expected 6 Neurons
print([neuron.name for neuron in first_order])


# Test network 2
second_input, second_output = get_second_test_network(0.0)
second_order = deduce_neuron_invocation_order(second_input, second_output)

print("Second 2:") # expected 9 Neurons
print([neuron.name for neuron in second_order])