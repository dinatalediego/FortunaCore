from app.services.data_loader import load_ab_test
from scipy import stats
import pandas as pd


def analyze_ab_test(metric="converted"):
    df = load_ab_test()
    control = df[df["variant"] == "control"][metric]
    treatment = df[df["variant"] == "treatment"][metric]
    if metric == "converted":
        conv_c, conv_t = control.mean(), treatment.mean()
        n_c, n_t = len(control), len(treatment)
        p_pool = (control.sum() + treatment.sum()) / (n_c + n_t)
        se = (p_pool * (1-p_pool) * (1/n_c + 1/n_t)) ** 0.5
        z = (conv_t - conv_c) / se
        p_value = 2 * (1 - stats.norm.cdf(abs(z)))
        return {
            "metric": metric,
            "control_rate": round(float(conv_c), 4),
            "treatment_rate": round(float(conv_t), 4),
            "absolute_lift": round(float(conv_t-conv_c), 4),
            "relative_lift": round(float((conv_t/conv_c)-1), 4),
            "z_stat": round(float(z), 4),
            "p_value": round(float(p_value), 5),
            "is_significant_95": bool(p_value < .05),
            "interpretation": "Treatment improves conversion" if conv_t > conv_c else "No positive lift detected"
        }
    else:
        t_stat, p_value = stats.ttest_ind(treatment, control, equal_var=False)
        return {
            "metric": metric,
            "control_mean": round(float(control.mean()), 4),
            "treatment_mean": round(float(treatment.mean()), 4),
            "difference": round(float(treatment.mean() - control.mean()), 4),
            "t_stat": round(float(t_stat), 4),
            "p_value": round(float(p_value), 5),
            "is_significant_95": bool(p_value < .05)
        }
