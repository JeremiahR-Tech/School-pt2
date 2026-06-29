#!/usr/bin/env python
# coding: utf-8

# In[29]:


import scipy.io.wavfile as wavfile
import scipy
import scipy.fftpack as fftpk
import statistics as st
import numpy as np
from matplotlib import pyplot as plt


# In[30]:


def DFT(x):
    """
    Function to calculate the 
    discrete Fourier Transform 
    of a 1D real-valued signal x
    """

    N = len(x)
    n = np.arange(N)
    k = n.reshape((N, 1))
    e = np.exp(-2j * np.pi * k * n / N)
    
    X = np.dot(e, x)
    
    return X


# In[31]:


def removeOutliers(x, outlierConstant):
    a = np.array(x)
    upper_quartile = np.percentile(a, 75)
    lower_quartile = np.percentile(a, 25)
    IQR = (upper_quartile - lower_quartile) * outlierConstant
    quartileSet = (lower_quartile - IQR, upper_quartile + IQR)
    resultList = []
    for y in a.tolist():
        if y >= quartileSet[0] and y <= quartileSet[1]:
            resultList.append(y)
    return resultList


# In[ ]:


def main():

    print("This program will tell the difference between the number 1, 6 or neither once when an WAV audio file is inputed.")
    print("Please wait as the program trains with avaliable data files from Project A")
    """
    Number 1 mode array
    This array will store the mode of all one sound
    files and then average them. This average will
    be used with standard deviation to tell if a
    sound clip is a one, six or neither
    """
    hzs_1 = []
    
    # First the number 1
    for i in range(0,39):
        s_rate, signal = wavfile.read(f"Project A Data/Project A Data/1_jackson_{i}.wav")

        X = DFT(signal)
        X = removeOutliers(abs(X), 1.5)

        # calculate the frequency
        N = len(X)
        n = np.arange(N)
        T = N/s_rate
        freq = n/T

        # Storing the hertz for max value
        X = np.array(X)
        norm_X = X/max(X)
        hz = -1
        for i in range(norm_X.size):
            if norm_X[i] == 1:
                hz = i
                break # The hzs that is max freqency
        
        hzs_1.append(hz)

    max_range_1 = st.mean(hzs_1) + st.stdev(hzs_1)
    min_range_1 = st.mean(hzs_1) - st.stdev(hzs_1)

    hzs_6 = []
    
    # Second the number 6
    for i in range(0,39):
        s_rate, signal = wavfile.read(f"Project A Data/Project A Data/6_jackson_{i}.wav")

        X = DFT(signal)
        X = removeOutliers(abs(X), 1.5)

        # calculate the frequency
        N = len(X)
        n = np.arange(N)
        T = N/s_rate
        freq = n/T

        # Storing the hertz for max value
        X = np.array(X)
        norm_X = X/max(X)
        hz = -1
        for i in range(norm_X.size):
            if norm_X[i] == 1:
                hz = i
                break # The hzs that is max freqency
        
        hzs_6.append(hz)

    max_range_6 = st.mean(hzs_6) + st.stdev(hzs_6)
    min_range_6 = st.mean(hzs_6) - st.stdev(hzs_6)

# Trained both, now we need to ask the user for input for which one 
    while(1):
        print("Ready for user input. Please type the path for the file (Or press Q to quit): ")
        file = input()
        if( (file == 'Q') or (file == 'q') ):
            break
        else:
            try:
                s_rate, signal = wavfile.read(file)
        
                X = DFT(signal)
                X = removeOutliers(abs(X), 1.5)
        
                # calculate the frequency
                N = len(X)
                n = np.arange(N)
                T = N/s_rate
                freq = n/T
        
                # Storing the hertz for max value
                X = np.array(X)
                norm_X = X/max(X)
                hz = -1
                for i in range(norm_X.size):
                    if norm_X[i] == 1:
                        hz = i
                        break # The hzs that is max freqency

                if( (hz > min_range_1) and (hz < max_range_1) ):
                    print("The number is 1.")
                elif( (hz > min_range_6) and (hz < max_range_6) ):
                    print("The number is 6.")
                else:
                    print("Not either number.")
            except NameError:
                print(f"[ERROR] {NameError}")
                print("Wrong input. Try again.\n")

    print("Thank you for running this program!")


# In[35]:


if __name__ == "__main__":
    main()


# In[ ]:




