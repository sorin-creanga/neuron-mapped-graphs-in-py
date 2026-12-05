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
    
