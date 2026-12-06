import math
import cmath

def read_signal(filepath):
    x_indices = []
    y_amplitudes = []
    
    with open(filepath, 'r') as f:
        for _ in range(3):
            f.readline()
            
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split()
            if len(parts) >= 2:
                index = int(float(parts[0]))
                amplitude = float(parts[1])
                
                x_indices.append(index)
                y_amplitudes.append(amplitude)
                
    return x_indices, y_amplitudes

def save_signal(filepath, x, y):
    with open(filepath, 'w') as f:
        f.write("0\n")
        f.write("0\n")
        f.write(f"{len(x)}\n")
        for i in range(len(x)):
            f.write(f"{x[i]} {y[i]}\n")

def multiply_signal(x, y, scalar):
    new_y = []
    for amplitude in y:
        new_y.append(amplitude * scalar)
    return x, new_y

def add_multiple_signals(signals):
    if not signals:
        return [], []
        
    global_min_idx = float('inf')
    global_max_idx = float('-inf')
    
    for x_list, y_list in signals:
        if x_list:
            current_min = min(x_list)
            current_max = max(x_list)
            if current_min < global_min_idx:
                global_min_idx = current_min
            if current_max > global_max_idx:
                global_max_idx = current_max
                
    if global_min_idx == float('inf'):
        return [], []
        
    result_x = list(range(int(global_min_idx), int(global_max_idx) + 1))
    result_y = [0.0] * len(result_x)
    
    for x_list, y_list in signals:
        for i in range(len(x_list)):
            current_x = x_list[i]
            current_y = y_list[i]
            position = int(current_x - global_min_idx)
            result_y[position] += current_y
            
    return result_x, result_y

def subtract_signals(sig1, sig2):
    x_list1, y_list1 = sig1
    x_list2, y_list2 = sig2
    
    global_min_idx = min(min(x_list1) if x_list1 else float('inf'), 
                         min(x_list2) if x_list2 else float('inf'))
    global_max_idx = max(max(x_list1) if x_list1 else float('-inf'), 
                         max(x_list2) if x_list2 else float('-inf'))
                         
    if global_min_idx == float('inf'):
        return [], []
        
    result_x = list(range(int(global_min_idx), int(global_max_idx) + 1))
    result_y = [0.0] * len(result_x)
    
    for i in range(len(x_list1)):
        pos = int(x_list1[i] - global_min_idx)
        result_y[pos] += y_list1[i]
        
    for i in range(len(x_list2)):
        pos = int(x_list2[i] - global_min_idx)
        result_y[pos] -= y_list2[i]
        
    return result_x, result_y

def square_signal(x, y):
    new_y = [val ** 2 for val in y]
    return x, new_y

def normalize_signal(x, y, norm_type):
    if not y: return x, y
    min_y = min(y)
    max_y = max(y)
    
    if min_y == max_y:
        if norm_type == "0 to 1":
            return x, [0.0]*len(y)
        else:
            return x, [0.0]*len(y)
            
    range_y = max_y - min_y
    new_y = []
    for val in y:
        norm_val = (val - min_y) / range_y
        if norm_type == "-1 to 1":
            norm_val = 2 * norm_val - 1
        new_y.append(norm_val)
    return x, new_y

def accumulate_signal(x, y):
    new_y = []
    current_sum = 0.0
    for val in y:
        current_sum += val
        new_y.append(current_sum)
    return x, new_y

def quantize_signal(x, y, levels=None, bits=None):
    if bits is not None:
        levels = 2 ** bits
        
    if not y or levels is None or levels <= 0:
        return x, [], y, [], []
        
    min_y = min(y)
    max_y = max(y)
    
    if levels == 1:
        delta = 0
    else:
        delta = (max_y - min_y) / levels
    
    intervals = []
    quantized_y = []
    errors = []
    encoded = []
    
    for val in y:
        if delta == 0:
            interval = 0
        else:
            interval = int((val - min_y) / delta)
            
        if interval >= levels:
            interval = levels - 1
            
        q_val = min_y + delta * (interval + 0.5)
        
        intervals.append(interval + 1)
        quantized_y.append(q_val)
        errors.append(q_val - val)
        
        if bits is not None:
            enc_str = format(interval, f'0{bits}b')
        else:
            b = math.ceil(math.log2(levels)) if levels > 1 else 1
            enc_str = format(interval, f'0{b}b')
            
        encoded.append(enc_str)

    return x, intervals, quantized_y, errors, encoded

def read_freq_signal(filepath):
    amplitudes = []
    phases = []

    with open(filepath, 'r') as f:
        for _ in range(3):
            f.readline()

        for line in f:
            parts = line.replace('f', '').split()
            if len(parts) >= 2:
                amplitudes.append(float(parts[0]))
                phases.append(float(parts[1]))

    return amplitudes, phases

def save_freq_signal(filepath, amplitudes, phases):
    with open(filepath, 'w') as f:
        f.write("1\n")
        f.write("0\n")
        f.write(f"{len(amplitudes)}\n")
        for i in range(len(amplitudes)):
            f.write(f"{amplitudes[i]} {phases[i]}\n")

def fourier_transform(values, inverse=False):
    N = len(values)
    sign = 1 if inverse else -1
    result = []

    twiddle = []
    for m in range(N):
        angle = 2 * math.pi * m / N
        twiddle.append(complex(math.cos(angle), sign * math.sin(angle)))

    for k in range(N):
        total = 0j
        for n in range(N):
            total += values[n] * twiddle[(k * n) % N]

        if inverse:
            total = total / N
        result.append(total)

    return result

def dft(y):
    X = fourier_transform(y)
    amplitudes = []
    phases = []
    for value in X:
        amplitudes.append(math.sqrt(value.real ** 2 + value.imag ** 2))
        phases.append(math.atan2(value.imag, value.real))
    return amplitudes, phases

def idft(amplitudes, phases):
    X = []
    for i in range(len(amplitudes)):
        X.append(cmath.rect(amplitudes[i], phases[i]))

    x = fourier_transform(X, inverse=True)
    samples = []
    for value in x:
        samples.append(value.real)
    return samples

def frequencies(N, fs):
    return [k * fs / N for k in range(N)]

def normalize_amplitudes(amplitudes):
    max_amp = max(amplitudes) if amplitudes else 0
    if max_amp == 0:
        return [0.0] * len(amplitudes)
    return [a / max_amp for a in amplitudes]

def dominant_frequencies(freqs, amplitudes):
    normalized = normalize_amplitudes(amplitudes)
    dominant = []
    for i in range(len(freqs)):
        if normalized[i] > 0.5:
            dominant.append(freqs[i])
    return dominant

def remove_dc_component(y):
    amplitudes, phases = dft(y)
    amplitudes[0] = 0.0
    phases[0] = 0.0
    return idft(amplitudes, phases)

def convolve_signals(x1, y1, x2, y2):
    if not y1 or not y2:
        return [], []

    start_index = min(x1) + min(x2)
    result_length = len(y1) + len(y2) - 1
    result_y = [0.0] * result_length

    for i in range(len(y1)):
        for j in range(len(y2)):
            result_y[i + j] += y1[i] * y2[j]

    result_x = list(range(start_index, start_index + result_length))
    return result_x, result_y

def moving_average(x, y, window):
    if window < 1 or window > len(y):
        return [], []

    result_y = []
    for i in range(len(y) - window + 1):
        result_y.append(sum(y[i:i + window]) / window)

    return x[:len(result_y)], result_y

def first_derivative(x, y):
    result_y = []
    for i in range(1, len(y)):
        result_y.append(y[i] - y[i - 1])
    return x[1:], result_y

def second_derivative(x, y):
    result_y = []
    for i in range(1, len(y) - 1):
        result_y.append(y[i + 1] - 2 * y[i] + y[i - 1])
    return x[1:-1], result_y

def shift_signal(x, y, k):
    shifted_x = []
    for index in x:
        shifted_x.append(index + k)
    return shifted_x, list(y)

def fold_signal(x, y):
    folded_x = []
    for index in reversed(x):
        folded_x.append(-index)
    return folded_x, list(reversed(y))

def remove_dc_time_domain(y):
    if not y:
        return []

    mean = sum(y) / len(y)
    result = []
    for value in y:
        result.append(value - mean)
    return result

FILTER_TYPES = ["Low pass", "High pass", "Band pass", "Band stop"]
MAX_FILTER_LENGTH = 10001

WINDOWS = [
    ("Rectangular", 21, 0.9),
    ("Hanning", 44, 3.1),
    ("Hamming", 53, 3.3),
    ("Blackman", 74, 5.5),
]

def read_filter_specs(filepath):
    specs = {}
    with open(filepath, 'r') as f:
        for line in f:
            if "=" in line:
                key, value = line.split("=", 1)
                specs[key.strip()] = value.strip()
    return specs

def choose_window(stop_attenuation):
    for name, max_attenuation, transition_factor in WINDOWS:
        if stop_attenuation <= max_attenuation:
            return name, transition_factor
    raise ValueError("Stopband attenuation above 74 dB is not supported by these windows.")

def window_value(name, n, N):
    if name == "Hanning":
        return 0.5 + 0.5 * math.cos(2 * math.pi * n / N)
    if name == "Hamming":
        return 0.54 + 0.46 * math.cos(2 * math.pi * n / N)
    if name == "Blackman":
        return (0.42 + 0.5 * math.cos(2 * math.pi * n / (N - 1))
                + 0.08 * math.cos(4 * math.pi * n / (N - 1)))
    return 1.0

def low_pass_response(n, fc):
    if n == 0:
        return 2 * fc
    angle = n * 2 * math.pi * fc
    return 2 * fc * math.sin(angle) / angle

def ideal_response(filter_type, n, fc1, fc2=None):
    if filter_type == "Low pass":
        return low_pass_response(n, fc1)

    delta = 1 if n == 0 else 0
    if filter_type == "High pass":
        return delta - low_pass_response(n, fc1)

    band = low_pass_response(n, fc2) - low_pass_response(n, fc1)
    if filter_type == "Band pass":
        return band
    return delta - band

def design_fir_filter(filter_type, fs, stop_attenuation, transition_band, f1, f2=None):
    matches = [t for t in FILTER_TYPES if t.lower() == filter_type.strip().lower()]
    if not matches:
        raise ValueError(f"Unknown filter type: {filter_type}")
    filter_type = matches[0]
    is_band = filter_type.startswith("Band")

    if fs <= 0 or transition_band <= 0:
        raise ValueError("Sampling frequency and transition band must be positive.")
    if is_band and (f2 is None or f1 >= f2):
        raise ValueError("Band filters need F1 smaller than F2.")

    window_name, transition_factor = choose_window(stop_attenuation)

    delta_f = transition_band / fs
    N = math.ceil(round(transition_factor / delta_f, 9))
    if N % 2 == 0:
        N += 1
    if N < 3 or N > MAX_FILTER_LENGTH:
        raise ValueError(f"The transition band gives N = {N}; it must be between 3 and {MAX_FILTER_LENGTH}.")

    half_band = transition_band / 2
    if filter_type == "Low pass":
        edges = [f1 + half_band]
    elif filter_type == "High pass":
        edges = [f1 - half_band]
    elif filter_type == "Band pass":
        edges = [f1 - half_band, f2 + half_band]
    else:
        edges = [f1 + half_band, f2 - half_band]

    normalized = [edge / fs for edge in edges]
    for value in normalized:
        if value <= 0 or value >= 0.5:
            raise ValueError("Adjusted cutoff frequencies must lie between 0 and FS/2.")
    if is_band and normalized[0] >= normalized[1]:
        raise ValueError("The transition band is too wide for this F1 to F2 range.")

    half = (N - 1) // 2
    positive_side = []
    for n in range(half + 1):
        hd = ideal_response(filter_type, n, *normalized)
        positive_side.append(hd * window_value(window_name, n, N))

    coefficients = positive_side[:0:-1] + positive_side
    indices = list(range(-half, half + 1))
    return indices, coefficients, window_name

def normalized_correlation(y1, y2, periodic=True):
    if not y1 or not y2:
        raise ValueError("Both signals need at least one sample.")

    x1 = list(y1)
    x2 = list(y2)
    if len(x1) != len(x2):
        padded_length = len(x1) + len(x2) - 1
        x1 = x1 + [0.0] * (padded_length - len(x1))
        x2 = x2 + [0.0] * (padded_length - len(x2))
    N = len(x1)

    energy1 = 0.0
    energy2 = 0.0
    for n in range(N):
        energy1 += x1[n] ** 2
        energy2 += x2[n] ** 2
    if energy1 == 0 or energy2 == 0:
        raise ValueError("A signal whose samples are all zero has no normalized correlation.")
    denominator = math.sqrt(energy1 * energy2) / N

    result = []
    for j in range(N):
        total = 0.0
        for n in range(N):
            if periodic:
                total += x1[n] * x2[(n + j) % N]
            elif n + j < N:
                total += x1[n] * x2[n + j]
        r12 = total / N
        result.append(r12 / denominator)

    return list(range(N)), result

def time_delay(correlation, ts):
    best_lag = 0
    for j in range(len(correlation)):
        if abs(correlation[j]) > abs(correlation[best_lag]):
            best_lag = j
    return best_lag, best_lag * ts
