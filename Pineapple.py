import numpy as np

# Function 1: Read values from a file into a NumPy array
def read_values_from_file(filename):
        with open(filename, 'r') as file:
            values = [float(line.strip()) for line in file if line.strip()]
        return np.array(values)
   
print(read_values_from_file(r"c:\Users\6222137\Downloads\test_values.txt"))

# Function 2: Read Oscillatory Wave Data and Compute Statistics
def read_oscillatory_wave_data(filename):

        data = np.loadtxt(filename, delimiter=',')
        lengths = data[:, 0]
        amplitudes = data[:, 1]
        mean_amp = np.mean(amplitudes)
        max_amp = np.max(amplitudes)
        return data, mean_amp, max_amp
 
print(read_oscillatory_wave_data(r"c:\Users\6222137\Downloads\test_oscillatory_wave.csv"))

# Function 3: Read Standing Wave Data and Compute Wave Speed
def read_standing_wave_data(filename, mass_per_unit_length=1.0):
    data = np.loadtxt(filename, delimiter=',')
    lengths = data[:, 0]
    tensions = data[:, 1]
    wave_speeds = np.sqrt(tensions /1)
    return data, wave_speeds
 
print(read_standing_wave_data(r"c:\Users\6222137\Downloads\standing_wave.csv"))
