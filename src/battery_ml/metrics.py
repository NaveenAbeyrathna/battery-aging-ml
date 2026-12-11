import numpy as np


def error_in_cycles(true_log, predicted_log):
    """
    model works in log10(cycles), so turn it back into cycles
    Calculate RMSE and MAPE in cycles, not log10(cycles)
    
    """
    true_cycles = 10 ** true_log
    predicted_cycles = 10 ** predicted_log

    
    differences = true_cycles - predicted_cycles
    rmse = np.sqrt(np.mean(differences ** 2))

    percent_errors = np.abs(differences) / true_cycles * 100
    mape = np.mean(percent_errors)

    return round(rmse), round(mape, 1)