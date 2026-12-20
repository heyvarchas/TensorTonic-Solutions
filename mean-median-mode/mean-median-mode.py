from collections import Counter
import numpy as np
import statistics

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    d = {'mean': sum(x)/len(x)}
    d['median'] = sorted(x)[len(x)//2] if len(x)%2 != 0 else (sorted(x)[int(len(x)/2)] + sorted(x)[int(len(x)/2 - 1)]) / 2
    d['mode'] = statistics.mode(x)

    return d