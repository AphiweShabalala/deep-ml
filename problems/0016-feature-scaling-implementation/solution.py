import numpy as np
def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    
    data_min = np.min(data, axis=0)
    data_max = np.max(data, axis=0)

    data_range = data_max - data_min
    safe_range = np.where(data_range == 0, 1, data_range)

    min_max = (data - data_min)/safe_range

    mean = np.mean(data, axis=0)
    std = np.std(data, axis=0)

    std_safe = np.where(std == 0 ,1, std)
    standard_scaler = (data - mean)/ std_safe

    return np.round(standard_scaler, 4), np.round(min_max, 4)



    