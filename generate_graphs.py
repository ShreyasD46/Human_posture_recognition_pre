import matplotlib.pyplot as plt
import numpy as np

# Set clean aesthetic styling
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')

# 1. Combined Figure (Side-by-side)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), dpi=300)

# Chart 1: Latency Comparison on Raspberry Pi 4B
models = ['OpenPose\n(CMU)', 'YOLOv8-Pose\n(Nano)', 'BlazePose Lite\n(Sthira - Ours)', 'MoveNet\n(Lightning)']
latencies = [850, 82, 42, 34]
colors = ['#d9534f', '#f0ad4e', '#28a745', '#0275d8']

bars = ax1.bar(models, latencies, color=colors, width=0.55, edgecolor='#333333', linewidth=1)
ax1.axhline(100, color='#cc0000', linestyle='--', linewidth=1.5, label='100ms Real-Time Budget Limit')
ax1.set_ylabel('Inference Latency on Pi 4B (ms) — Log Scale', fontsize=11, fontweight='bold')
ax1.set_title('Edge Inference Latency on Raspberry Pi 4B\n(Lower is Better)', fontsize=12, fontweight='bold', pad=10)
ax1.set_yscale('log')
ax1.legend(loc='upper right', frameon=True)

for bar in bars:
    yval = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, yval * 1.25, f'{int(yval)} ms', ha='center', va='bottom', fontsize=10, fontweight='bold')

# Chart 2: Mean Absolute Error in Vrikshasana (Tree Pose)
models_err = ['MoveNet\n(2D COCO)', 'YOLOv8-Pose\n(2D COCO)', 'BlazePose Lite\n(3D Metric Depth)']
errors = [8.4, 7.9, 2.6]
colors_err = ['#f0ad4e', '#f0ad4e', '#28a745']

bars2 = ax2.bar(models_err, errors, color=colors_err, width=0.45, edgecolor='#333333', linewidth=1)
ax2.set_ylabel('Joint Angle Error (Degrees °)', fontsize=11, fontweight='bold')
ax2.set_title('Mean Absolute Angular Error (MAE) in Vrikshasana\n(Lower is Better)', fontsize=12, fontweight='bold', pad=10)
ax2.set_ylim(0, 11)

for bar in bars2:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, yval + 0.35, f'{yval}°', ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('pose_model_benchmarks.png', dpi=300)
plt.close()

# Also save standalone graphs so they can be inserted individually into slides
# Individual Graph 1
plt.figure(figsize=(7, 5), dpi=300)
bars = plt.bar(models, latencies, color=colors, width=0.55, edgecolor='#333333', linewidth=1)
plt.axhline(100, color='#cc0000', linestyle='--', linewidth=1.5, label='100ms Real-Time Limit')
plt.ylabel('Inference Latency on Pi 4B (ms)', fontsize=11, fontweight='bold')
plt.title('Edge Inference Latency Comparison', fontsize=13, fontweight='bold', pad=10)
plt.yscale('log')
plt.legend(loc='upper right', frameon=True)
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval * 1.25, f'{int(yval)} ms', ha='center', va='bottom', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('latency_comparison.png', dpi=300)
plt.close()

# Individual Graph 2
plt.figure(figsize=(7, 5), dpi=300)
bars2 = plt.bar(models_err, errors, color=colors_err, width=0.45, edgecolor='#333333', linewidth=1)
plt.ylabel('Mean Absolute Error (Degrees °)', fontsize=11, fontweight='bold')
plt.title('Vrikshasana Joint Angle Estimation Error', fontsize=13, fontweight='bold', pad=10)
plt.ylim(0, 11)
for bar in bars2:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.35, f'{yval}°', ha='center', va='bottom', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('vrikshasana_mae_comparison.png', dpi=300)
plt.close()

print("Successfully generated all graph images!")
