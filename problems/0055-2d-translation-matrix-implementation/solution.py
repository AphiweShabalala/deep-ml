import numpy as np
def translate_object(points, tx, ty):
    array = np.asarray(points, dtype=float)

    ones = np.ones((array.shape[0],1))

    homogeneous_pts = np.hstack([array,ones])

    translation_matrix =np.array(
        [[1.0,0.0,tx],[0.0,1.0,ty],[0.0,0.0,1.0]]
    )
    translated = homogeneous_pts @ translation_matrix.T
    return translated[:,:2].tolist()
