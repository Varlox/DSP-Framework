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
        print("Shift_Fold_Signal Test case failed, your signal have different length from the expected one")
        return False
    for i in range(len(Your_indices)):
        if(Your_indices[i]!=expected_indices[i]):
            print("Shift_Fold_Signal Test case failed, your signal have different indicies from the expected one")
            return False
    for i in range(len(expected_samples)):
        if abs(Your_samples[i] - expected_samples[i]) < 0.01:
            continue
        else:
            print("Correlation Test case failed, your signal have different values from the expected one")
            return False
    print("Correlation Test case passed successfully")
    return True

def run_correlation_tests():
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    task_dir = os.path.dirname(curr_dir)
    dsp_dir = os.path.dirname(task_dir)
    if dsp_dir not in sys.path:
        sys.path.insert(0, dsp_dir)
    import dsp_logic

    cases = [
        ("Correlation Test 1 (same length)", curr_dir),
        ("Correlation Test 2 (different lengths)", os.path.join(task_dir, "drive-download-20261206T091815Z-1-001")),
    ]

    results = []
    for name, folder in cases:
        x1, y1 = dsp_logic.read_signal(os.path.join(folder, "Corr_input signal1.txt"))
        x2, y2 = dsp_logic.read_signal(os.path.join(folder, "Corr_input signal2.txt"))
        x, y = dsp_logic.normalized_correlation(y1, y2)
        results.append((name, Compare_Signals(os.path.join(folder, "CorrOutput.txt"), x, y)))
    return results

if __name__ == '__main__':
    run_correlation_tests()
