import { useEffect, useState } from "react";
import "./PoseDemo.css";

/**
 * Static illustration demonstration of a yoga pose.
 *
 * User clicks "I'm Ready" → 3-2-1-Go countdown → onReady().
 */
export default function PoseDemo({ poseId, poseInfo, onReady }) {
  const [countdown, setCountdown] = useState(null);   // null | 3 | 2 | 1 | "go"
  const [countdownLeaving, setCountdownLeaving] = useState(false);
  const [imgError, setImgError] = useState(false);

  // Map poseId to the generated illustration files
  const illustrationSrc = `/${poseId}_illustration.jpg`;
  const isGym = poseInfo?.category === "gym";
  const displayName = poseInfo?.name || poseInfo?.label || (isGym ? "Gym Exercise" : "Yoga Pose");

  // Countdown logic
  useEffect(() => {
    if (countdown === null) return;

    if (countdown === "go") {
      // Start fade-out, then call onReady
      setCountdownLeaving(true);
      const t = setTimeout(() => onReady(), 700);
      return () => clearTimeout(t);
    }

    if (countdown > 0) {
      const t = setTimeout(
        () => setCountdown((c) => (c === 1 ? "go" : c - 1)),
        1000
      );
      return () => clearTimeout(t);
    }
  }, [countdown, onReady]);

  const handleReady = () => {
    setCountdownLeaving(false);
    setCountdown(3);
  };

  return (
    <>
      <div className="demo-overlay">
        <span className="demo-label-pulse">{isGym ? "Exercise Briefing" : "Watch the demo"}</span>

        <div className="demo-figure-container">
          {!imgError ? (
            <img 
              src={illustrationSrc} 
              alt={displayName} 
              onError={() => setImgError(true)}
              style={{ width: '100%', height: '100%', objectFit: 'cover', borderRadius: '24px' }}
            />
          ) : (
            <div style={{
              width: '100%', height: '100%', borderRadius: '24px',
              background: 'linear-gradient(135deg, #1e293b 0%, #0f172a 100%)',
              display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
              border: '2px solid rgba(255,255,255,0.1)', padding: 20, textAlign: 'center'
            }}>
              <div style={{ fontSize: 64, marginBottom: 12 }}>{isGym ? "🏋️" : "🧘"}</div>
              <div style={{ fontSize: 20, fontWeight: 800, color: '#f8fafc', marginBottom: 6 }}>{displayName}</div>
              {poseInfo?.muscle_groups && (
                <div style={{ fontSize: 13, color: '#94a3b8' }}>
                  Target: {poseInfo.muscle_groups.join(", ")}
                </div>
              )}
            </div>
          )}
        </div>

        <div className="demo-info">
          <h2>{displayName}</h2>
          <p>{poseInfo?.instructions || ""}</p>
          <div className="target-hold">
            {isGym 
              ? "Target: Dynamic Repetitions & Form Scoring" 
              : `Target hold: ${poseInfo?.hold_time_target || 15}s`}
          </div>
        </div>

        {countdown === null && (
          <button className="demo-ready-btn" onClick={handleReady}>
            I'm Ready
          </button>
        )}
      </div>

      {/* Countdown overlay */}
      {countdown !== null && (
        <div className={`countdown-overlay${countdownLeaving ? " leaving" : ""}`}>
          {countdown === "go" ? (
            <div className="demo-go-text">Go!</div>
          ) : (
            <div className="countdown-number" key={countdown}>
              {countdown}
            </div>
          )}
        </div>
      )}
    </>
  );
}
