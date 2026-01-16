import math
import random

def microstrip_impedance(er, W, t, d):
    
    w_over_d = W / d
    
    if w_over_d <= 1:
        F = (1 + 12 * (d / W))**(-0.5) + 0.04 * (1 - w_over_d)**2
    else:
        F = (1 + 12 * (d / W))**(-0.5)
        
    er_eff = (er + 1) / 2 + ((er - 1) / 2) * F - ((er - 1) / 4.6) * (t / d) / math.sqrt(w_over_d)
    
    if w_over_d <= 1:
        Z0 = (60 / math.sqrt(er_eff)) * math.log(8 * d / W + W / (4 * d))
    else:
        Z0 = (120 * math.pi) / (math.sqrt(er_eff) * (w_over_d + 1.393 + 0.667 * math.log(w_over_d + 1.444)))
        
    return er_eff, Z0

def microstrip_design(er, Z0, t, d):

    A = (Z0 / 60) * math.sqrt((er + 1) / 2) + ((er - 1) / (er + 1)) * (0.23 + 0.11 / er)
    B = (60 * math.pi**2) / (Z0 * math.sqrt(er))
    
    if A > 1.52:
        w_over_d = (8 * math.exp(A)) / (math.exp(2 * A) - 2)
    else:
        term1 = B - 1 - math.log(2 * B - 1)
        term2 = ((er - 1) / (2 * er)) * (math.log(B - 1) + 0.39 - 0.61 / er)
        w_over_d = (2 / math.pi) * (term1 + term2)
        
    W = w_over_d * d
    
    er_eff, _ = microstrip_impedance(er, W, t, d)
    
    return er_eff, W

if __name__ == "__main__":
    d = 1.2
    er = 4.6
    t = 1e-3   
    
    target_Z0_values = [25, 40, 50, 80, 110]
    
    print(f"{'Target Z0 (Ω)':<15} | {'x factor':<10} | {'Width W (mm)':<15} | {'Calculated Z0':<15} | {'Diff (%)':<10}")
    print("-" * 80)
    
    for base_z0 in target_Z0_values:
        x = random.random()
        Z0_target = base_z0 * (1 + x)
        
        _, W_found = microstrip_design(er, Z0_target, t, d)
        
        _, Z0_calc = microstrip_impedance(er, W_found, t, d)
        
        diff = abs(Z0_target - Z0_calc) / Z0_target * 100
        
        print(f"{Z0_target:<15.2f} | {x:<10.4f} | {W_found:<15.4f} | {Z0_calc:<15.2f} | {diff:<10.4f}")