import numpy as np
import matplotlib.pyplot as plt

# =====================================================================
# 1. CALIBRATED PARAMETERS (Real book scale: a = 10 mm)
# =====================================================================
a = 10.0
num_x = 500 # Maximum resolution for micrometric zoom
x_vals = np.linspace(1e-5, a - 1e-7, num_x)
profile_y = np.sqrt(np.maximum(0, (a**(4/3)) * (x_vals**(2/3)) - x_vals**2))

# Exact data from the Quantum Inflection station and Orifice
x_inf = 0.1696
r_inf = 2.5636
x_ori = 0.0
r_ori = 0.2154

# =====================================================================
# 2. FINELY ADJUSTED DETAIL BLUEPRINT RENDERING
# =====================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(10, 7), dpi=100)

# Drawing of the real profile in the focus zone
ax.plot(x_vals, profile_y, 'k-', linewidth=3, label='Real Profile - David Morin, Harvard University, 2002 (Envelope)')
ax.plot(x_vals, -profile_y, 'k-', linewidth=3)

# Closure of the central orifice
ax.plot([x_ori, x_ori], [-r_ori, r_ori], 'k-', linewidth=2)

# Approximation of the Deep Finishing Local Cone with 1,384.55% format
ax.plot([x_ori, x_inf], [r_ori, r_inf], 'm--', linewidth=1.8, 
        label='Local Finishing Cone Approximation\n(1,384.55%) [Angle: 85.87°]')
ax.plot([x_ori, x_inf], [-r_ori, -r_inf], 'm--', linewidth=1.8)

# --- PRECISE RELOCATION OF REQUESTED LABELS ---
# 1. Point B Name: clean move to the right of the orange dot
ax.text(0.5, 2.56, 'Point B:\nInflection', color='orange', 
        fontsize=9, ha='left', va='center', fontweight='semibold')

# 2. Orange label (ø Inflection): lowered vertical position
ax.text(0.5, 2.0, 'Inflection ø\n5.13 mm', color='orange', 
        ha='left', va='center', fontweight='bold', fontsize=9)

# 3. Purple label (ø Orifice): centered in the right hollow space
ax.text(0.5, 0.0, 'Orifice ø\n0.431 mm', color='purple', 
        ha='left', va='center', fontweight='bold', fontsize=9)

# 4. Green label (ΔX Local): lowered exactly to the height of the star (-2.85)
ax.text(0.5, -2.85, 'ΔX Local\n0.17 mm', color='darkgreen', 
        ha='left', va='center', fontweight='bold', fontsize=9)

# Basic markers (Orange dot and lower Inflection green star marker)
ax.scatter([x_inf], [r_inf], color='orange', s=100, zorder=5)
ax.scatter([x_inf], [-r_inf], color='darkgreen', marker='*', s=60, zorder=5)

# Strict 1:1 scale configuration
ax.set_aspect('equal', adjustable='box')

# Definitive structural blueprint formatting
ax.set_title("DETAIL TECHNICAL BLUEPRINT: Fixed Finishing Cavity and Deep Attack Cone (1:1 Scale)", 
             fontsize=11, fontweight='bold', pad=15)
ax.set_xlabel("X Axis - Axial Proximity to Focus (mm)", fontsize=10)
ax.set_ylabel("Y Axis - Transverse Radius (mm)", fontsize=10)
ax.set_xlim(-0.5, 1.5)
ax.set_ylim(-3.5, 3.5)
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(loc="upper left", fontsize=9)

plt.tight_layout()
plt.show()
