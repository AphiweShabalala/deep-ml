import numpy as np

def train_softmaxreg(X: np.ndarray, y: np.ndarray, learning_rate: float, iterations: int) -> tuple[list[float], ...]:
    """
    Gradient-descent training algorithm for Softmax regression, optimizing parameters with Cross Entropy loss.
    """
    # Your code here
    C = int(np.max(y))+1
    x_b = np.hstack([np.ones((X.shape[0],1)),X])
    w = np.zeros((C,x_b.shape[1]))
    Y_onehot = np.eye(C)[y]
    losses = []

    for _ in range(iterations):
        z = x_b @ w.T
        z_shifted = z - np.max(z, axis=1, keepdims=True)
        exp_Z = np.exp(z_shifted)
        P = exp_Z/np.sum(exp_Z,axis=1,keepdims=True)

        loss = -np.sum(Y_onehot * np.log(P))
        losses.append(round(float(loss),4))

        grad_w = (P-Y_onehot).T @ x_b

        w = w - learning_rate * grad_w

    return w.round(4).tolist(), losses



    pass