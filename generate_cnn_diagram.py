import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Set figure size and resolution
fig, ax = plt.subplots(figsize=(15, 8.5), dpi=300)
ax.set_facecolor('#f8f9fa')
fig.patch.set_facecolor('#ffffff')

# Remove axis lines and ticks
ax.set_xlim(0, 15)
ax.set_ylim(0, 8.5)
ax.axis('off')

# Title
ax.text(7.5, 8.1, "MediaPipe BlazePose — Multi-Task CNN Architecture & Inference Pipeline",
        ha='center', va='center', fontsize=16, fontweight='bold', color='#1a252f')
ax.text(7.5, 7.7, "Edge-Native Deep Learning Pipeline for 3D Human Pose Estimation & Biomechanical Angle Scoring",
        ha='center', va='center', fontsize=11, color='#555555', style='italic')

def draw_stage_box(ax, x, y, w, h, title, fill_color, border_color):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15",
                                  facecolor=fill_color, edgecolor=border_color, linewidth=2, alpha=0.35)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h - 0.25, title, ha='center', va='top', fontsize=11, fontweight='bold', color=border_color)

def draw_block(ax, x, y, w, h, title, subtitle="", fill_color="#ffffff", border_color="#2c3e50", title_color="#2c3e50"):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                                  facecolor=fill_color, edgecolor=border_color, linewidth=1.5, zorder=3)
    ax.add_patch(rect)
    if subtitle:
        ax.text(x + w/2, y + h/2 + 0.14, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color=title_color, zorder=4)
        ax.text(x + w/2, y + h/2 - 0.18, subtitle, ha='center', va='center', fontsize=8, color='#555555', zorder=4)
    else:
        ax.text(x + w/2, y + h/2, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color=title_color, zorder=4)

def draw_arrow(ax, start, end, label=""):
    ax.annotate('', xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color="#2c3e50", lw=1.8, shrinkA=3, shrinkB=3, mutation_scale=15),
                zorder=5)
    if label:
        mid_x = (start[0] + end[0]) / 2
        mid_y = (start[1] + end[1]) / 2 + 0.12
        ax.text(mid_x, mid_y, label, ha='center', va='bottom', fontsize=8, fontweight='bold', color='#2c3e50', zorder=6)

# Stage 1: Input & ROI Alignment
draw_stage_box(ax, 0.4, 0.8, 3.1, 6.5, "Stage 1: Adaptive ROI & Tracking", "#e8f4f8", "#0275d8")
draw_block(ax, 0.7, 5.7, 2.5, 0.85, "Input Video Frame", "640 × 480 × 3 (RGB Stream)", "#ffffff", "#0275d8")
draw_block(ax, 0.7, 4.2, 2.5, 0.85, "BlazeFace Detector", "Frame 0 / Tracking Lost", "#fff3cd", "#856404")
draw_block(ax, 0.7, 2.7, 2.5, 0.85, "Temporal Keypoint Prior", "Frame n > 0 (Cached Pose)", "#d4edda", "#155724")
draw_block(ax, 0.7, 1.2, 2.5, 0.85, "ROI Bounding Box", "Cropped Person Region", "#ffffff", "#0275d8")

draw_arrow(ax, (1.95, 5.7), (1.95, 5.05))
draw_arrow(ax, (1.95, 4.2), (1.95, 3.55))
draw_arrow(ax, (1.95, 2.7), (1.95, 2.05))

# Stage 2: Deep CNN Backbone
draw_stage_box(ax, 3.9, 0.8, 3.3, 6.5, "Stage 2: Core CNN Backbone", "#eef9e8", "#28a745")
draw_block(ax, 4.2, 5.6, 2.7, 0.85, "Input Normalization", "Resize: 256 × 256 × 3", "#ffffff", "#28a745")
draw_block(ax, 4.2, 4.1, 2.7, 0.95, "Depthwise Separable Convs", "MobileNetV2 / BlazeNet\nInverted Residual Blocks", "#ffffff", "#28a745")
draw_block(ax, 4.2, 2.6, 2.7, 0.85, "Feature Pyramid Network", "Cross-Scale Spatial Fusion", "#ffffff", "#28a745")
draw_block(ax, 4.2, 1.2, 2.7, 0.85, "Bottleneck Latent Vector", "Compressed Representation", "#ffffff", "#28a745")

draw_arrow(ax, (3.2, 1.62), (4.2, 6.0), label="Crop")
draw_arrow(ax, (5.55, 5.6), (5.55, 5.05))
draw_arrow(ax, (5.55, 4.1), (5.55, 3.45))
draw_arrow(ax, (5.55, 2.6), (5.55, 2.05))

# Stage 3: Multi-Task Output Heads
draw_stage_box(ax, 7.6, 0.8, 3.4, 6.5, "Stage 3: Multi-Task Output Heads", "#fef9e7", "#f0ad4e")
draw_block(ax, 7.9, 5.2, 2.8, 1.1, "2D Heatmap Head", "Softmax Activation\n(x, y) Planar Coordinates", "#ffffff", "#d9534f")
draw_block(ax, 7.9, 3.5, 2.8, 1.1, "Depth Regression Head", "Linear Activation\n(z) Metric Depth rel. to Hips", "#ffffff", "#0275d8")
draw_block(ax, 7.9, 1.7, 2.8, 1.1, "Visibility & Occlusion Head", "Sigmoid Activation\nKeypoint Confidence (0–1)", "#ffffff", "#5cb85c")

draw_arrow(ax, (6.9, 1.62), (7.9, 5.75))
draw_arrow(ax, (6.9, 1.62), (7.9, 4.05))
draw_arrow(ax, (6.9, 1.62), (7.9, 2.25))

# Stage 4: Post-Processing & Feedback
draw_stage_box(ax, 11.4, 0.8, 3.2, 6.5, "Stage 4: Edge Post-Processing", "#f4ecf7", "#6f42c1")
draw_block(ax, 11.7, 5.2, 2.6, 1.0, "33 3D Keypoint Tensor", "[33 × (x, y, z, conf)]\nMetric Space Representation", "#ffffff", "#6f42c1")
draw_block(ax, 11.7, 3.5, 2.6, 1.0, "One-Euro Filter", "Velocity-Adaptive\nJitter Elimination (σ=0.6°)", "#ffffff", "#6f42c1")
draw_block(ax, 11.7, 1.7, 2.6, 1.1, "Biomechanical Engine", "Euclidean Joint Angles (θ)\nRep FSM & Form Score (0-100)", "#ffffff", "#6f42c1")

draw_arrow(ax, (10.7, 5.75), (11.7, 5.7))
draw_arrow(ax, (10.7, 4.05), (11.7, 5.5))
draw_arrow(ax, (10.7, 2.25), (11.7, 5.3))

draw_arrow(ax, (13.0, 5.2), (13.0, 4.5))
draw_arrow(ax, (13.0, 3.5), (13.0, 2.8))

# Feedback loop arrow from Keypoint Tensor back to Stage 1 Prior
path_x = [13.0, 13.0, 2.5]
path_y = [5.7, 0.35, 0.35]
ax.plot([13.0, 13.0], [5.2, 0.4], color='#6c757d', linestyle='--', linewidth=1.5, zorder=2)
ax.plot([13.0, 1.95], [0.4, 0.4], color='#6c757d', linestyle='--', linewidth=1.5, zorder=2)
ax.annotate('', xy=(1.95, 2.7), xytext=(1.95, 0.4),
            arrowprops=dict(arrowstyle="-|>", color="#6c757d", linestyle="--", lw=1.5, mutation_scale=12),
            zorder=2)
ax.text(7.5, 0.5, "Feedback Temporal Prior to Next Frame (Fast Tracking Loop)",
        ha='center', va='center', fontsize=8.5, fontweight='bold', color='#495057',
        bbox=dict(boxstyle="round,pad=0.2", facecolor='#ffffff', edgecolor='#ced4da'))

plt.tight_layout()
output_path = 'cnn_pipeline_architecture.png'
plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
plt.close()
print(f"Successfully generated {output_path} at 300 DPI!")
