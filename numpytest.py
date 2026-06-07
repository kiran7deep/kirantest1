import numpy as np
data=[0.1,0.2,0.5,float('nan'),108.1]
def find_anamolies(data, threshold = 10.0):
    arr=np.array(data)
    nan_indices =  np.where(np.isnan(arr))[0]
    spike_indices = np.where(np.abs(arr) > threshold)[0]
    return {"nans": nan_indices.tolist(), "spikes": spike_indices.tolist()}
    
