import numpy as np
def translate_object(points, tx, ty):
    array = np.asarray(points, dtype=float)
    translated = array + np.array([tx,ty])
    return translated.tolist()
