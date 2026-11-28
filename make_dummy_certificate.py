#!/usr/bin/env python3
import json
D = {
  "residual_norm":"[1.0e-9, 1.1e-9]","residual_threshold":"[1.0e-8, 1.1e-8]",
  "decay_at_infinity":"[0.0, 1.0e-6]","gradient_decay":"[0.0, 1.0e-6]",
  "cells":[{"lower":"[0.0, 0.0]","value":"[0.5, 0.5]","upper":"[1.0, 1.0]"}],
  "layer_decomposition":{"count":7,"ok":True},"multiplier_density":"[0.9, 1.1]",
  "contraction_ratio":"[0.49, 0.51]","fixed_point_ball":{"radius":"[0.9, 1.1]"},
  "weak_topology_closure":{"ok":True},
  "symmetries":{"rot_y3":"2*pi/19","rot_y1":"pi","period":"S/2"},
  "kappa": 19,
  "Gamma": [{"type":"R_pi_over_kappa"},{"type":"R_star"}],
  "fields": {"W_a_alpha":{},"W_r":{},"F_a_alpha":{},"xi":{},"e":{},"psi":{},"b":{}},
  "M": "[1.0, 2.0]",
  "multiplier_min": "[0.1, 0.2]",
  "tree": {"nodes":[{"N_matrix":[[1,0],[0,1]]}]},
  "w": "[0.78, 0.78]", "w_star": "[0.78, 0.78]",
  "c_w": "[0.5, 0.6]",
  "omega": "[1.0, 2.0]",
  "d_j": ["[1.0, 2.0]"],
  "V_invertible": True,
  "S": {"0": "[0.35, 0.37]"},
  "S_max": "[1.0, 2.0]",
  "n_inf_0":"[0.0, 0.1]","n_2_0":"[0.0, 0.1]","n_inf_1":"[0.0, 0.1]",
  "n_3_1":"[0.0, 0.1]","n_3_r":"[0.0, 0.1]","s_minus":"[0.0, 0.01]",
  "c_r":"[1.0, 2.0]","c_prime_3":"[1.0, 2.0]","c_dprime_3":"[1.0, 2.0]",
  "adjoint_fields":[{"n_psi":"[0.1, 0.2]","a_tilde_j":"[1.0, 2.0]","norm":"L3"}],
}
with open("dummy_certificate.json","w") as f: json.dump(D, f, indent=2)
print("Wrote dummy_certificate.json (extended schema)")
