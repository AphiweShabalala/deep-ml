import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    probabilities=[]
    squared_errors=[]

    for x,y in zip(features,labels):
        z = sum(w_i * x_i for w_i,x_i in zip(weights,x)) + bias

        probability = 1/(1+math.exp(-z))
        probabilities.append(round(probability,4))

        squared_errors.append((probability-y)**2)

    mse = round(sum(squared_errors)/len(labels),4)
    return probabilities, mse