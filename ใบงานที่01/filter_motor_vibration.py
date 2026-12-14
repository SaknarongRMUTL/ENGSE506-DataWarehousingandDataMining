vibrations = [10, 20, 30, 40, 50]
window_size = 3

def smooth_vibrations(vibrations, window_size):
    smoothed_signal = []
    window = []
    for val in vibrations:
        window += [val]
        if len(window) > window_size:
            window.pop(0)  
        if len(window) == window_size:
            avg = sum(window) / window_size
            smoothed_signal += [avg]
    return smoothed_signal

result = smooth_vibrations(vibrations, window_size)
print(f"Input vibrations : {vibrations}")
print(f"Window size      : {window_size}")
print(f"Smoothed Signal  : {result}")