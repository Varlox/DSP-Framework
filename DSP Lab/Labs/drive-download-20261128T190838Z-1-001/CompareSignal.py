import os
import sys

def Compare_Signals(file_name,Your_indices,Your_samples):
    expected_indices=[]
    expected_samples=[]
    with open(file_name, 'r') as f:
        line = f.readline()
        line = f.readline()
        line = f.readline()
        line = f.readline()
        while line:
            # process line
            L=line.strip()
            if len(L.split(' '))==2:
                L=line.split(' ')
                V1=int(L[0])
                V2=float(L[1])
                expected_indices.append(V1)
                expected_samples.append(V2)
                line = f.readline()
            else:
                break
    print("Current Output Test file is: ")
    print(file_name)
    print("\n")
    if (len(expected_samples)!=len(Your_samples)) or (len(expected_indices)!=len(Your_indices)):
        print("Test case failed, your signal have different length from the expected one")
        return False
    for i in range(len(Your_indices)):
        if(Your_indices[i]!=expected_indices[i]):
            print("Test case failed, your signal have different indicies from the expected one")
            return False
    for i in range(len(expected_samples)):
        if abs(Your_samples[i] - expected_samples[i]) < 0.01:
            continue
        else:
            print("Test case failed, your signal have different values from the expected one")
            return False
    print("Test case passed successfully")
    return True

TEST_CASES = [
    (1, "Low pass coefficients", "LPFCoefficients.txt"),
    (2, "Low pass filtered ECG", "ecg_low_pass_filtered.txt"),
    (3, "High pass coefficients", "HPFCoefficients.txt"),
    (4, "High pass filtered ECG", "ecg_high_pass_filtered.txt"),
    (5, "Band pass coefficients", "BPFCoefficients.txt"),
    (6, "Band pass filtered ECG", "ecg_band_pass_filtered.txt"),
    (7, "Band stop coefficients", "BSFCoefficients.txt"),
    (8, "Band stop filtered ECG", "ecg_band_stop_filtered.txt"),
]

def run_fir_tests():
    parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)
    import dsp_logic

    curr_dir = os.path.dirname(os.path.abspath(__file__))
    results = []
    for number, title, output_file in TEST_CASES:
        case_dir = os.path.join(curr_dir, f"Testcase {number}")
        specs = dsp_logic.read_filter_specs(os.path.join(case_dir, "Filter Specifications.txt"))

        if "FC" in specs:
            f1, f2 = float(specs["FC"]), None
        else:
            f1, f2 = float(specs["F1"]), float(specs["F2"])

        x, y, window_name = dsp_logic.design_fir_filter(
            specs["FilterType"], float(specs["FS"]), float(specs["StopBandAttenuation"]),
            float(specs["TransitionBand"]), f1, f2)

        input_file = os.path.join(case_dir, "ecg400.txt")
        if os.path.exists(input_file):
            signal_x, signal_y = dsp_logic.read_signal(input_file)
            x, y = dsp_logic.convolve_signals(signal_x, signal_y, x, y)

        name = f"FIR Test {number}: {title}"
        results.append((name, Compare_Signals(os.path.join(case_dir, output_file), x, y)))
    return results

if __name__ == '__main__':
    run_fir_tests()
