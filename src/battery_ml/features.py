import numpy as np 

def compute_features(cells):
    summary = cells["summary"]

    q10 =cells["cycles"]["9"]["Qdlin"]
    q100=cells["cycles"]["99"]["Qdlin"]

    delta_q= q100-q10

    log_var_dq=np.log10(np.var(delta_q))
    log_min_dq=np.log10(abs(np.min(delta_q)))

    capacity_c2 = summary["QD"][1]
    
    charge_time = np.mean(summary["chargetime"][1:6])
     
    max_temp = np.max(summary["Tmax"][1:100])
    
    results = {}
    results["log_var_dq"]=log_var_dq
    results["log_min_dq"]=log_min_dq

    results["capacity_c2"] = capacity_c2
    results["charge_time"] = charge_time
    results["max_temp"] = max_temp

    return results
