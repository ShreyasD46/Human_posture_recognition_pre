import matplotlib.pyplot as plt
import numpy as np

# Set aesthetic style
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')

# Figure 1: Combined Side-by-Side Comparison (300 DPI)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=300)
fig.patch.set_facecolor('#ffffff')

# -------------------------------------------------------------
# Chart 1: Mean Absolute Error (MAE) Across Asana Joints
# -------------------------------------------------------------
joints = ['Standing Knee\n(Open View)', 'Lifted Knee\n(Abduction)', 'Lifted Ankle\n(Contact Zone)']
x = np.arange(len(joints))
width = 0.35

kinect_mae = [1.9, 3.4, 5.8]
sthira_mae = [2.6, 2.7, 2.8]

bars1 = ax1.bar(x - width/2, kinect_mae, width, label='Microsoft Kinect v2 (ToF Depth)', color='#0275d8', edgecolor='#333333', linewidth=1)
bars2 = ax1.bar(x + width/2, sthira_mae, width, label='Sthira Edge AI (Monocular RGB)', color='#28a745', edgecolor='#333333', linewidth=1)

ax1.set_ylabel('Mean Absolute Error (Degrees °)', fontsize=11, fontweight='bold')
ax1.set_title('Joint Angle Estimation Error in Vrikshasana\n(Lower is Better)', fontsize=12, fontweight='bold', pad=12)
ax1.set_xticks(x)
ax1.set_xticklabels(joints, fontsize=10, fontweight='bold')
ax1.set_ylim(0, 7.5)
ax1.legend(loc='upper left', frameon=True, fontsize=9.5)

# Add values above bars
for bar in bars1:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, yval + 0.18, f'{yval}°', ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#0275d8')

for bar in bars2:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, yval + 0.18, f'{yval}°', ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#28a745')

# Annotation on Contact Zone
ax1.annotate('IR Point-Cloud\nMerging Zone', xy=(2 - width/2, 5.8), xytext=(1.5, 6.4),
             arrowprops=dict(facecolor='#d9534f', shrink=0.08, width=1.5, headwidth=6),
             fontsize=8.5, fontweight='bold', color='#d9534f', ha='center')

# -------------------------------------------------------------
# Chart 2: Contact Zone Tracking Confidence & State Stability
# -------------------------------------------------------------
categories = ['High Confidence\nTracked State (%)', 'Degraded / Inferred\nState (%)']
x2 = np.arange(len(categories))

# In contact zone: Kinect has 58.3% Tracked, 41.7% Inferred. Sthira has 91.2% High Confidence, 8.8% Marginal.
kinect_conf = [58.3, 41.7]
sthira_conf = [91.2, 8.8]

bars3 = ax2.bar(x2 - width/2, kinect_conf, width, label='Microsoft Kinect v2', color='#0275d8', edgecolor='#333333', linewidth=1)
bars4 = ax2.bar(x2 + width/2, sthira_conf, width, label='Sthira Edge AI', color='#28a745', edgecolor='#333333', linewidth=1)

ax2.set_ylabel('Tracking State Distribution (%)', fontsize=11, fontweight='bold')
ax2.set_title('Limb-Contact Tracking State in Vrikshasana\n(Foot Resting on Medial Thigh)', fontsize=12, fontweight='bold', pad=12)
ax2.set_xticks(x2)
ax2.set_xticklabels(categories, fontsize=10, fontweight='bold')
ax2.set_ylim(0, 110)
ax2.legend(loc='upper right', frameon=True, fontsize=9.5)

for bar in bars3:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, yval + 2, f'{yval}%', ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#0275d8')

for bar in bars4:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, yval + 2, f'{yval}%', ha='center', va='bottom', fontsize=9.5, fontweight='bold', color='#28a745')

plt.tight_layout()
output_path = 'kinect_vs_edge_ai_benchmarks.png'
plt.savefig(output_path, dpi=300)
plt.close()

# -------------------------------------------------------------
# Also create a standalone Deployment Footprint & Cost graph
# -------------------------------------------------------------
fig, (ax3, ax4) = plt.subplots(1, 2, figsize=(11, 4.5), dpi=300)
fig.patch.set_facecolor('#ffffff')

# Deployment Hardware Cost ($ USD)
systems = ['Kinect v2 +\nHost Desktop PC', 'Sthira Edge Kiosk\n(Raspberry Pi 4B)']
costs = [450, 75]
colors_cost = ['#d9534f', '#28a745']

bars_cost = ax3.bar(systems, costs, color=colors_cost, width=0.45, edgecolor='#333333', linewidth=1)
ax3.set_ylabel('Hardware Setup Cost ($ USD)', fontsize=11, fontweight='bold')
ax3.set_title('Deployment Hardware Cost\n(Lower is Better)', fontsize=12, fontweight='bold', pad=10)
ax3.set_ylim(0, 520)

for bar in bars_cost:
    yval = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2, yval + 15, f'${yval}', ha='center', va='bottom', fontsize=11, fontweight='bold')

# Minimum Standoff Distance (m)
distances = [2.6, 1.4]
bars_dist = ax4.bar(systems, distances, color=['#0275d8', '#28a745'], width=0.45, edgecolor='#333333', linewidth=1)
ax4.set_ylabel('Minimum Clearance Required (Meters)', fontsize=11, fontweight='bold')
ax4.set_title('Room Standoff Distance\n(Lower Clearance is Better for Kiosks)', fontsize=12, fontweight='bold', pad=10)
ax4.set_ylim(0, 3.2)

for bar in bars_dist:
    yval = bar.get_height()
    ax4.text(bar.get_x() + bar.get_width()/2, yval + 0.1, f'{yval} m', ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
output_path2 = 'kinect_vs_edge_footprint.png'
plt.savefig(output_path2, dpi=300)
plt.close()

print("Successfully generated kinect_vs_edge_ai_benchmarks.png and kinect_vs_edge_footprint.png!")
