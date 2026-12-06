import numpy as np

def calculate_psi(ref_probs, cur_probs):
    p = np.clip(np.array(ref_probs), 1e-4, None)
    q = np.clip(np.array(cur_probs), 1e-4, None)
    return float(np.sum((q - p) * np.log(q / p)))

if __name__ == "__main__":
    # Пример из варианта 6
    ref = [0.25, 0.25, 0.25, 0.25]
    cur = [0.45, 0.25, 0.20, 0.10]
    psi_val = calculate_psi(ref, cur)
    status = "тревога" if psi_val > 0.25 else ("предупреждение" if psi_val >= 0.1 else "стабильно")
    print(f"PSI = {psi_val:.3f} ({status})")
