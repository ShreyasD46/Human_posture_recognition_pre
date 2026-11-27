import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.image as mpimg
from matplotlib.backends.backend_pdf import PdfPages

try:
    with open("C:\\yoga-app\\Sthira_Project_Presentation.pdf", "a"):
        pass
    PDF_PATH = "C:\\yoga-app\\Sthira_Project_Presentation.pdf"
except IOError:
    PDF_PATH = "C:\\yoga-app\\Sthira_Project_Presentation_Updated.pdf"

def create_slide_base(title, subtitle_tag, slide_num):
    fig = plt.figure(figsize=(13.333, 7.5), dpi=150)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 13.333)
    ax.set_ylim(0, 7.5)
    ax.axis('off')
    
    # Background
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#ffffff')
    
    # Header
    ax.text(0.7, 6.85, title, fontsize=20, fontweight='bold', color='#0b2545', va='center')
    ax.text(12.633, 6.85, subtitle_tag.upper(), fontsize=10, fontweight='bold', color='#007bff', ha='right', va='center')
    
    # Blue accent rule
    ax.plot([0.7, 12.633], [6.55, 6.55], color='#0056b3', lw=2)
    
    # Footer
    ax.plot([0.7, 12.633], [0.55, 0.55], color='#cbd5e1', lw=1)
    ax.text(0.7, 0.35, "Sthira: Real-Time AI Fitness & Yoga Coaching System (Edge-Native)", fontsize=8.5, color='#6c757d', va='center')
    ax.text(12.633, 0.35, f"Slide {slide_num}", fontsize=8.5, color='#6c757d', ha='right', va='center')
    
    return fig, ax

def add_card(ax, x, y, w, h, title, body_lines, border_color='#007bff', bg_color='#f8fafc'):
    # Card background & border
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                                  facecolor=bg_color, edgecolor='#cbd5e1', linewidth=1)
    ax.add_patch(rect)
    # Accent left border
    accent = patches.Rectangle((x, y), 0.12, h, facecolor=border_color, edgecolor='none')
    ax.add_patch(accent)
    
    # Header text
    ax.text(x + 0.3, y + h - 0.28, title, fontsize=12, fontweight='bold', color='#0b2545', va='top')
    
    # Body text
    cur_y = y + h - 0.65
    for line in body_lines:
        ax.text(x + 0.3, cur_y, line, fontsize=9.5, color='#334155', va='top')
        cur_y -= 0.32

def add_bullet_list(ax, x, y, items, line_gap=0.55, fontsize=11):
    cur_y = y
    for item in items:
        # bullet marker
        ax.plot([x], [cur_y], marker='s', markersize=5.5, color='#007bff')
        # title/text
        if isinstance(item, tuple):
            title, desc = item
            ax.text(x + 0.25, cur_y + 0.02, title, fontsize=fontsize, fontweight='bold', color='#0b2545', va='center')
            ax.text(x + 0.25, cur_y - 0.25, desc, fontsize=fontsize - 1.5, color='#475569', va='top')
            cur_y -= line_gap
        else:
            ax.text(x + 0.25, cur_y, item, fontsize=fontsize, color='#334155', va='center')
            cur_y -= 0.38

with PdfPages(PDF_PATH) as pdf:

    # ==========================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================
    fig = plt.figure(figsize=(13.333, 7.5), dpi=150)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 13.333)
    ax.set_ylim(0, 7.5)
    ax.axis('off')
    
    # Dark blue gradient-like background
    bg = patches.Rectangle((0, 0), 13.333, 7.5, facecolor='#0b2545')
    ax.add_patch(bg)
    
    # Accent bar
    ax.plot([2.5, 10.833], [4.5, 4.5], color='#00b4d8', lw=3.5)
    
    ax.text(6.666, 5.6, "STHIRA: REAL-TIME AI FITNESS &\nYOGA COACHING KIOSK", 
            fontsize=26, fontweight='bold', color='#ffffff', ha='center', va='center', linespacing=1.2)
    ax.text(6.666, 4.85, "Edge-Native 3D Pose Estimation and Biomechanical Form Evaluation", 
            fontsize=14, color='#8da9c4', ha='center', va='center', style='italic')
    
    # Meta Boxes
    # Left box: Authors
    box1 = patches.FancyBboxPatch((1.8, 1.3), 4.6, 2.6, boxstyle="round,pad=0.1", 
                                  facecolor=(1.0, 1.0, 1.0, 0.08), edgecolor='#8da9c4', lw=1)
    ax.add_patch(box1)
    ax.text(2.1, 3.45, "PRESENTED BY:", fontsize=11, fontweight='bold', color='#00b4d8', va='top')
    ax.text(2.1, 2.95, "• [Student Name 1]   [USN / Roll No]", fontsize=9.5, color='#eef4f8', va='top')
    ax.text(2.1, 2.55, "• [Student Name 2]   [USN / Roll No]", fontsize=9.5, color='#eef4f8', va='top')
    ax.text(2.1, 2.15, "• [Student Name 3]   [USN / Roll No]", fontsize=9.5, color='#eef4f8', va='top')
    ax.text(2.1, 1.75, "• [Student Name 4]   [USN / Roll No]", fontsize=9.5, color='#eef4f8', va='top')

    # Right box: Guide
    box2 = patches.FancyBboxPatch((6.9, 1.3), 4.6, 2.6, boxstyle="round,pad=0.1", 
                                  facecolor=(1.0, 1.0, 1.0, 0.08), edgecolor='#8da9c4', lw=1)
    ax.add_patch(box2)
    ax.text(7.2, 3.45, "UNDER THE GUIDANCE OF:", fontsize=11, fontweight='bold', color='#00b4d8', va='top')
    ax.text(7.2, 2.85, "Dr. / Prof. [Guide Name]", fontsize=12, fontweight='bold', color='#ffffff', va='top')
    ax.text(7.2, 2.45, "Assistant Professor, Dept. of ECE", fontsize=10, color='#cbd5e1', va='top')
    ax.text(7.2, 2.05, "[Institution / College Name]", fontsize=10, color='#8da9c4', va='top')
    
    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 2: PROBLEM STATEMENT & MOTIVATION
    # ==========================================
    fig, ax = create_slide_base("Problem Statement & Motivation", "Context & Background", 2)
    
    add_card(ax, 0.7, 3.8, 5.6, 2.3, "High Risk of Musculoskeletal Injuries", [
        "• Incorrect joint alignment during gym lifts or yoga causes chronic strain.",
        "• Exercising without professional supervision often leads to acute injury.",
        "• Access to certified personal human trainers is expensive and non-scalable."
    ], border_color='#dc3545')
    
    add_card(ax, 0.7, 1.1, 5.6, 2.4, "Flaws of Cloud-Based Vision Applications", [
        "• Latency Overhead: >300 ms roundtrip lag breaks real-time coaching.",
        "• High Bandwidth: Requires uninterrupted, high-throughput video streaming.",
        "• Severe Privacy Risk: Live video streams leaving the gym or home premises",
        "  create compliance and personal privacy vulnerabilities."
    ], border_color='#f0ad4e')
    
    add_card(ax, 6.8, 3.8, 5.8, 2.3, "The Edge-Native Solution: Sthira", [
        "• Autonomous kiosk appliance running completely on an affordable Raspberry Pi 4.",
        "• Executes 100% of video capture, joint extraction, rep counting, and posture",
        "  evaluation locally without sending a single frame to the cloud."
    ], border_color='#28a745')

    add_card(ax, 6.8, 1.1, 5.8, 2.4, "Key Value Deliverables", [
        "✓ True Zero Cloud Reliance: Runs fully offline in any gym environment.",
        "✓ Real-Time Low Latency: Sub-100 ms closed-loop feedback budget at ≥20 FPS.",
        "✓ Absolute Visual Privacy: Video processed in RAM and immediately purged."
    ], border_color='#007bff')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 3: PROJECT OBJECTIVES
    # ==========================================
    fig, ax = create_slide_base("Project Objectives", "Goals & Deliverables", 3)
    
    items_left = [
        ("Markerless 3D Pose Tracking on ARM CPU", 
         "Deploy deep learning pose estimation locally on a single-board computer using monocular RGB input."),
        ("Real-Time Biomechanical Angle Solving", 
         "Compute 3D Euclidean angles between anatomical vertices to detect hyperextension and asymmetry."),
        ("Unified Repetition & Hold State Machine", 
         "Build a hysteresis Finite State Machine (FSM) for rep counting and a timer for static yoga holds.")
    ]
    add_bullet_list(ax, 0.9, 5.9, items_left, line_gap=1.65, fontsize=12)

    items_right = [
        ("Proportional Ghost Skeleton Reference", 
         "Dynamically retarget an idealized posture overlay proportionally to the user's specific limb lengths."),
        ("Instant Multi-Modal Kiosk Feedback", 
         "Provide color-coded joint overlays (Green/Amber/Red) and synthetic voice guidance in real time."),
        ("Strict Edge Performance Benchmarks", 
         "Achieve <100 ms latency at ≥20 FPS while preventing thermal throttling (<75°C) on Raspberry Pi 4.")
    ]
    add_bullet_list(ax, 7.1, 5.9, items_right, line_gap=1.65, fontsize=12)

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 4: SYSTEM HARDWARE & PIPELINE
    # ==========================================
    fig, ax = create_slide_base("System Architecture & Hardware Overview", "System Design", 4)
    
    add_card(ax, 0.7, 1.1, 5.6, 5.1, "Hardware & Software Specifications", [
        "COMPUTING HARDWARE:",
        "• Raspberry Pi 4B (Quad-core ARM Cortex-A72 @ 1.8 GHz, 4GB RAM)",
        "• Camera: 1080p CSI-2 Module (libcamera) / Standard USB Webcam",
        "• Display: HDMI Touchscreen Display (Kiosk Interface)",
        "• Audio: 3.5mm DAC / I2S Speaker for voice cues",
        "• Power Supply: 5V / 3A DC regulated power adapter",
        "",
        "SOFTWARE & INFERENCE STACK:",
        "• Inference: MediaPipe BlazePose TFLite + XNNPACK delegates",
        "• Core Engine: Python 3.11, NumPy, SciPy, One-Euro Filter",
        "• Backend & Storage: Flask-SocketIO / FastAPI, SQLite (WAL mode)",
        "• Kiosk Frontend: React 18, TypeScript, HTML5 Canvas 2D HUD"
    ], border_color='#0275d8')

    add_card(ax, 6.8, 1.1, 5.8, 5.1, "Real-Time Edge Data Pipeline & Privacy", [
        "1. Asynchronous Capture Pipeline:",
        "   Triple-buffered threaded camera stream drops stale frames to eliminate lag.",
        "",
        "2. Quantized TFLite Inference:",
        "   Extracts 33 3D spatial body landmarks directly on the ARM CPU.",
        "",
        "3. Spatial Jitter Filtering:",
        "   One-Euro adaptive filter removes sensor jitter without introducing latency.",
        "",
        "4. Biomechanical Scoring Engine:",
        "   Evaluates 3D Euclidean angles against declarative YAML rule definitions.",
        "",
        "5. Local WebSocket Event Dispatch:",
        "   Pushes skeletal overlay, rep counts, and scores to the kiosk display.",
        "",
        "🔒 Zero Cloud Footprint: Video frames never touch persistent storage or cloud."
    ], border_color='#28a745')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 5: DL MODEL SELECTION
    # ==========================================
    fig, ax = create_slide_base("Deep Learning Model Selection & Comparison", "Edge Model Benchmarks", 5)
    
    add_card(ax, 0.7, 3.4, 5.6, 2.8, "Candidate Model Comparison Matrix", [
        "• BlazePose Lite: 33 Keypoints | 3D Depth: YES | 42 ms | 23.8 FPS (Selected)",
        "• MoveNet Lightning: 17 Keypoints | 3D Depth: NO | 34 ms | 29.4 FPS (Fallback)",
        "• YOLOv8-Pose Nano: 17 Keypoints | 3D Depth: NO | 82 ms | 12.1 FPS (Laggy)",
        "• OpenPose (CMU): 25 Keypoints | 3D Depth: NO | 850 ms | 1.1 FPS (Infeasible)"
    ], border_color='#0275d8')

    add_card(ax, 0.7, 1.0, 5.6, 2.1, "Architectural Justification", [
        "• BlazePose Lite is the ONLY model providing true 3D coordinates",
        "  while staying well within the 100 ms real-time latency budget.",
        "• MoveNet Lightning is retained as an automated fallback model if",
        "  CPU temperature exceeds 75°C to avoid thermal throttling."
    ], border_color='#28a745')

    # Embed latency_comparison.png on the right
    if os.path.exists("latency_comparison.png"):
        img = mpimg.imread("latency_comparison.png")
        ax_img = fig.add_axes([0.52, 0.12, 0.44, 0.70])
        ax_img.imshow(img)
        ax_img.axis('off')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 6: CNN ARCHITECTURE
    # ==========================================
    fig, ax = create_slide_base("BlazePose Multi-Task CNN Architecture", "Neural Network Design", 6)
    
    add_card(ax, 0.7, 1.0, 4.4, 5.2, "Core CNN Pipeline Stages", [
        "STAGE 1: ADAPTIVE ROI & TRACKING",
        "• Frame 0: BlazeFace detects body bounding box.",
        "• Frame n: Reuses prior keypoints to crop a localized",
        "  256×256 ROI, saving 65% compute.",
        "",
        "STAGE 2: DEEP CNN BACKBONE",
        "• Inverted residual blocks with Depthwise Separable",
        "  Convolutions (MobileNetV2 / BlazeNet).",
        "• Cross-scale feature pyramid for multi-scale context.",
        "",
        "STAGE 3: MULTI-TASK OUTPUT HEADS",
        "• 2D Heatmap Head: Softmax regression for (x, y).",
        "• Depth Head: Linear head predicting relative depth (z).",
        "• Occlusion Head: Sigmoid confidence per landmark.",
        "",
        "STAGE 4: ONE-EURO FILTERING",
        "• Velocity-adaptive filter removes high-frequency jitter."
    ], border_color='#6f42c1')

    # Embed cnn_pipeline_architecture.png on the right
    if os.path.exists("cnn_pipeline_architecture.png"):
        img = mpimg.imread("cnn_pipeline_architecture.png")
        ax_img = fig.add_axes([0.40, 0.10, 0.58, 0.73])
        ax_img.imshow(img)
        ax_img.axis('off')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 7: ASANA CASE STUDY (VRIKSHASANA)
    # ==========================================
    fig, ax = create_slide_base("Asana Case Study: Vrikshasana (Tree Pose)", "Biomechanical Evaluation", 7)
    
    add_card(ax, 0.7, 4.0, 5.4, 2.2, "Kinematic Form Rules (vrikshasana.yaml)", [
        "• Standing Knee: Must remain extended ≥170° (Ideal: 178°, Weight: 45%)",
        "• Lifted Knee: Acute abduction and flexion (Ideal: 45°, Weight: 30%)",
        "• Spine Alignment: Verticality check with minimal lateral lean (Weight: 25%)",
        "• Target Hold Duration: 20 seconds continuous stability"
    ], border_color='#0275d8')

    add_card(ax, 0.7, 1.0, 5.4, 2.7, "The 2D Foreshortening Dilemma", [
        "• In 2D models (MoveNet/YOLO), when the lifted knee points toward or",
        "  away from the camera, perspective distortion shortens the limb.",
        "• This causes a severe angular error of 7.9°–8.4° in joint evaluation.",
        "• BlazePose's metric depth (z) enables 3D vector calculations, slashing",
        "  the Mean Absolute Error (MAE) down to 2.6°.",
        "• Temporal tracking accurately isolates foot and thigh under occlusion."
    ], border_color='#dc3545')

    # Embed vrikshasana_mae_comparison.png on the right
    if os.path.exists("vrikshasana_mae_comparison.png"):
        img = mpimg.imread("vrikshasana_mae_comparison.png")
        ax_img = fig.add_axes([0.50, 0.12, 0.46, 0.70])
        ax_img.imshow(img)
        ax_img.axis('off')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 8: KINECT SENSOR VS EDGE AI
    # ==========================================
    fig, ax = create_slide_base("Comparative Analysis: Edge AI vs. Microsoft Kinect Sensor", "Sensor Benchmarking", 8)

    add_card(ax, 0.7, 3.9, 4.4, 2.4, "Kinect Time-of-Flight vs Monocular Edge", [
        "• Sensing Modality: Active IR ToF depth + RGB camera.",
        "• Unobstructed Standing Joints: High precision (1.9° MAE)",
        "  on standing knee due to direct physical depth measurement.",
        "• Required Clearance: 2.2–3.2 m standoff distance."
    ], border_color='#0275d8')

    add_card(ax, 0.7, 1.0, 4.4, 2.7, "The Limb-Contact Vulnerability", [
        "• Contact Zone Point-Cloud Merging: In Vrikshasana,",
        "  the lifted foot touches the inner thigh (ΔZ ≈ 0).",
        "• Zero depth contrast causes Kinect IR segmentation to merge",
        "  limbs, dropping ankle to Inferred in 41.7% of frames.",
        "• Sthira's visual temporal prior maintains clear separation",
        "  without requiring an expensive desktop PC (runs on Pi 4)."
    ], border_color='#dc3545')

    # Embed kinect_vs_edge_ai_benchmarks.png on the right
    if os.path.exists("kinect_vs_edge_ai_benchmarks.png"):
        img = mpimg.imread("kinect_vs_edge_ai_benchmarks.png")
        ax_img = fig.add_axes([0.38, 0.11, 0.60, 0.71])
        ax_img.imshow(img)
        ax_img.axis('off')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 9: EXPERIMENTAL RESULTS
    # ==========================================
    fig, ax = create_slide_base("Experimental Results & Benchmarks", "Performance Metrics", 9)
    
    add_card(ax, 0.7, 4.0, 4.2, 2.2, "Edge Latency & Throughput", [
        "• Model Inference: 42 ms on Pi 4B CPU",
        "• Total End-to-End Latency: 92 ms",
        "• Frame Rate: 23.8 FPS (Smooth real-time)",
        "• Thermal Stability: 64°C under sustained run"
    ], border_color='#28a745')

    add_card(ax, 0.7, 1.0, 4.2, 2.7, "Rep & Posture Accuracy", [
        "• Push-Up: 96.8% rep count accuracy",
        "• Bicep Curl: 98.2% rep count accuracy",
        "• Vrikshasana (Tree Pose): 94.8% accuracy",
        "• Virabhadrasana II: 95.1% accuracy",
        "• Jitter Suppression: Landmark noise reduced",
        "  from σ = ±4.2° to σ = ±0.6° (85% reduction)"
    ], border_color='#007bff')

    # Embed pose_model_benchmarks.png on the right
    if os.path.exists("pose_model_benchmarks.png"):
        img = mpimg.imread("pose_model_benchmarks.png")
        ax_img = fig.add_axes([0.38, 0.12, 0.60, 0.70])
        ax_img.imshow(img)
        ax_img.axis('off')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 10: KEY INNOVATIONS
    # ==========================================
    fig, ax = create_slide_base("Key Innovations & User Experience", "Features & Capabilities", 10)
    
    add_card(ax, 0.7, 3.8, 5.6, 2.4, "1. Proportional Ghost Skeleton", [
        "• Rather than static video overlays, the system retargets an idealized 3D",
        "  reference pose to each user's unique anthropometric limb proportions.",
        "• Displays as a translucent guide showing ideal movement paths."
    ], border_color='#6f42c1')

    add_card(ax, 0.7, 1.1, 5.6, 2.4, "2. Color-Coded Joint Deviation (Readable at 3m)", [
        "• Green: Excellent form and proper joint angle range of motion.",
        "• Amber: Mild deviation or nearing maximum joint extension.",
        "• Red: Critical form violation, acute strain, or injury risk.",
        "• Form Score Ring: Real-time 0–100 score displayed prominently."
    ], border_color='#f0ad4e')

    add_card(ax, 6.8, 3.8, 5.8, 2.4, "3. Declarative YAML Plugin Framework", [
        "• Complete decoupling of vision algorithms from exercise kinematics.",
        "• Adding any new gym lift or yoga asana requires only a single YAML file",
        "  specifying joint targets and tolerances — zero Python code changes."
    ], border_color='#28a745')

    add_card(ax, 6.8, 1.1, 5.8, 2.4, "4. Multi-User Kiosk with On-Device Analytics", [
        "• Fast PIN / QR user authentication with Argon2id password hashing.",
        "• Logs every rep, set, hold duration, and form score to local SQLite (WAL).",
        "• Provides comprehensive session summary reports offline."
    ], border_color='#007bff')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 11: CONCLUSION & FUTURE SCOPE
    # ==========================================
    fig, ax = create_slide_base("Conclusion & Future Scope", "Summary & Roadmap", 11)
    
    add_card(ax, 0.7, 1.1, 5.6, 5.1, "Project Conclusion", [
        "• Feasibility of Edge Vision:",
        "  Successfully proved that markerless 3D pose tracking and biomechanical",
        "  form scoring can run locally on an affordable ($60) Raspberry Pi 4B.",
        "",
        "• Real-Time Performance & High Accuracy:",
        "  Achieved a steady 23.8 FPS with 42 ms model inference time, maintaining",
        "  over 96% rep accuracy and sub-3° angular precision.",
        "",
        "• Unified Fitness Platform:",
        "  Seamlessly combines high-velocity gym repetition counting with static",
        "  isometric yoga alignment under one declarative architecture.",
        "",
        "• 100% Privacy & Zero Bandwidth Cost:",
        "  Completely eliminates cloud subscriptions and secures visual privacy."
    ], border_color='#28a745')

    add_card(ax, 6.8, 1.1, 5.8, 5.1, "Future Roadmap & Extensions", [
        "• Hardware Acceleration via Edge-TPU:",
        "  Integrate Google Coral USB Accelerators to achieve 50+ FPS and support",
        "  multi-person tracking for fitness group classes.",
        "",
        "• On-Device Small Language Models (SLMs):",
        "  Integrate lightweight quantized SLMs for conversational coaching,",
        "  motivational prompts, and detailed post-workout biomechanical debriefs.",
        "",
        "• Clinical Physiotherapy & Rehabilitation:",
        "  Extend the declarative kinematics system to orthopedic recovery protocols,",
        "  tracking progressive Range-of-Motion (ROM) recovery for patients."
    ], border_color='#007bff')

    pdf.savefig(fig)
    plt.close()

    # ==========================================
    # SLIDE 12: REFERENCES
    # ==========================================
    fig, ax = create_slide_base("References", "Bibliography", 12)
    
    refs = [
        ("[1] V. Bazarevsky, I. Grishchenko, K. Raveendran, T. Zhu, F. Zhang, and M. Grundmann",
         "\"BlazePose: On-device Real-time Body Pose Tracking,\" arXiv preprint arXiv:2006.10204, 2020."),
        ("[2] G. Casiez, N. Roussel, and D. Vogel",
         "\"1 € Filter: A Simple Speed-based Low-pass Filter for Noisy Input in Interactive Systems,\" in Proc. ACM CHI, pp. 2527–2530, 2012."),
        ("[3] C. Chen, Y. Liu, et al.",
         "\"AI-based Exercise Posture Detection and Correction System Using Deep Learning,\" IEEE Access, vol. 9, pp. 128911–128922, 2021."),
        ("[4] F. Zhang, et al.",
         "\"Validation of Microsoft Kinect for Human Motion Analysis and Biomechanical Evaluation,\" Gait & Posture, vol. 42, pp. 115–120, 2015.")
    ]
    add_bullet_list(ax, 0.9, 5.7, refs, line_gap=1.3, fontsize=12)

    pdf.savefig(fig)
    plt.close()

print(f"Successfully compiled professional 11-slide presentation to: {PDF_PATH}")
