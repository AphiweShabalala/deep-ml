import torch
import torch.nn as nn


def single_neuron_forward(x):
    """Forward pass of one fixed linear neuron.

    Args:
        x: torch.Tensor of shape (1, 3).

    Returns:
        Python float, the neuron output.
    """
    # TODO: build nn.Linear(3, 1), set fixed weight/bias under no_grad, return float output
    Layer= nn.Linear(3,1)

    with torch.no_grad():
        Layer.weight.copy_(torch.tensor([[0.5,-0.2,0.3]], dtype=torch.float32))
        Layer.bias.copy_(torch.tensor([0.1], dtype=torch.float32))

    x = torch.as_tensor(x, dtype=torch.float32)
    y_hat = Layer(x)
    return float(y_hat.item())
    pass
