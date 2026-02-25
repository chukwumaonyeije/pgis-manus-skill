#!/usr/bin/env python3
"""
PGIS Readiness Calculator
Calculates daily readiness status (GREEN/YELLOW/RED) based on physiological metrics.
Designed for endurance athletes managing Type 2 diabetes.
"""

from dataclasses import dataclass
from typing import Optional, List, Tuple
from enum import Enum


class ReadinessStatus(Enum):
    """Traffic light readiness status"""
    GREEN = "GREEN"
    YELLOW = "YELLOW"
    RED = "RED"


@dataclass
class Metrics:
    """Daily physiological metrics"""
    hrv: float  # Heart Rate Variability (Garmin scale)
    rhr: float  # Resting Heart Rate (bpm)
    sleep_hours: float  # Total sleep duration (hours)
    fasting_glucose: float  # Fasting blood glucose (mg/dL)
    doms: int  # Delayed Onset Muscle Soreness (0-10 scale)
    body_battery: int  # Garmin Body Battery (0-100)
    cgm_trend: str  # CGM trend arrow: "↑↑", "↑", "→", "↓", "↓↓"
    illness_signs: bool = False  # Any signs of illness/infection
    recent_strength: bool = False  # Strength session in last 24 hours
    training_load_48h: str = "low"  # "low", "moderate", "high"


@dataclass
class Baselines:
    """User's physiological baselines (customize these values)"""
    hrv_baseline: float = 30.5  # YOUR typical HRV - replace with your own value
    rhr_baseline: float = 57.0  # YOUR typical RHR - replace with your own value
    
    # Thresholds
    hrv_yellow_threshold: float = 0.10  # 10% deviation
    hrv_red_threshold: float = 0.15  # 15% deviation
    rhr_yellow_threshold: float = 5.0  # 5 bpm increase
    rhr_red_threshold: float = 8.0  # 8 bpm increase


class ReadinessCalculator:
    """Calculate daily readiness status based on PGIS algorithm"""
    
    def __init__(self, baselines: Optional[Baselines] = None):
        """Initialize calculator with custom baselines or defaults.
        
        IMPORTANT: Pass your own Baselines object with your personal values.
        The default values are examples and should be customized.
        """
        self.baselines = baselines or Baselines()
    
    def calculate(self, metrics: Metrics) -> Tuple[ReadinessStatus, List[str], List[str]]:
        """
        Calculate readiness status and return status, red flags, and yellow flags.
        
        Returns:
            Tuple of (ReadinessStatus, red_flags, yellow_flags)
        """
        red_flags = []
        yellow_flags = []
        
        # Check RED criteria
        red_flags.extend(self._check_red_criteria(metrics))
        
        # If any RED flags, return RED status
        if red_flags:
            return ReadinessStatus.RED, red_flags, []
        
        # Check YELLOW criteria
        yellow_flags.extend(self._check_yellow_criteria(metrics))
        
        # Check for high training load modifier
        if metrics.training_load_48h == "high" and yellow_flags:
            red_flags.append("High training load (48h) + suboptimal markers → elevated to RED")
            return ReadinessStatus.RED, red_flags, []
        
        # If any YELLOW flags, return YELLOW status
        if yellow_flags:
            return ReadinessStatus.YELLOW, [], yellow_flags
        
        # All clear - GREEN status
        return ReadinessStatus.GREEN, [], []
    
    def _check_red_criteria(self, metrics: Metrics) -> List[str]:
        """Check for RED (rest day) criteria"""
        flags = []
        
        # HRV check
        hrv_deviation = abs(metrics.hrv - self.baselines.hrv_baseline) / self.baselines.hrv_baseline
        if hrv_deviation > self.baselines.hrv_red_threshold:
            flags.append(f"HRV deviation >{self.baselines.hrv_red_threshold*100:.0f}% "
                        f"(Current: {metrics.hrv:.1f}, Baseline: {self.baselines.hrv_baseline:.1f})")
        
        # RHR check
        rhr_increase = metrics.rhr - self.baselines.rhr_baseline
        if rhr_increase > self.baselines.rhr_red_threshold:
            flags.append(f"RHR elevated >{self.baselines.rhr_red_threshold:.0f} bpm "
                        f"(Current: {metrics.rhr:.0f}, Baseline: {self.baselines.rhr_baseline:.0f})")
        
        # Sleep check
        if metrics.sleep_hours < 6.0:
            flags.append(f"Insufficient sleep: {metrics.sleep_hours:.1f} hrs (<6 hrs threshold)")
        
        # Glucose check
        if metrics.fasting_glucose > 110 or metrics.cgm_trend in ["↓↓"]:
            flags.append(f"Glucose unstable: {metrics.fasting_glucose:.0f} mg/dL, trend: {metrics.cgm_trend}")
        
        # DOMS check
        if metrics.doms > 5:
            flags.append(f"Excessive DOMS: {metrics.doms}/10 (>5 threshold)")
        
        # Body Battery check
        if metrics.body_battery < 30:
            flags.append(f"Low Body Battery: {metrics.body_battery}/100 (<30 threshold)")
        
        # Illness check
        if metrics.illness_signs:
            flags.append("Signs of illness or infection present")
        
        return flags
    
    def _check_yellow_criteria(self, metrics: Metrics) -> List[str]:
        """Check for YELLOW (modified training) criteria"""
        flags = []
        
        # HRV check
        hrv_deviation = abs(metrics.hrv - self.baselines.hrv_baseline) / self.baselines.hrv_baseline
        if self.baselines.hrv_yellow_threshold < hrv_deviation <= self.baselines.hrv_red_threshold:
            flags.append(f"HRV deviation {self.baselines.hrv_yellow_threshold*100:.0f}-{self.baselines.hrv_red_threshold*100:.0f}% "
                        f"(Current: {metrics.hrv:.1f}, Baseline: {self.baselines.hrv_baseline:.1f})")
        
        # RHR check
        rhr_increase = metrics.rhr - self.baselines.rhr_baseline
        if self.baselines.rhr_yellow_threshold < rhr_increase <= self.baselines.rhr_red_threshold:
            flags.append(f"RHR elevated {self.baselines.rhr_yellow_threshold:.0f}-{self.baselines.rhr_red_threshold:.0f} bpm "
                        f"(Current: {metrics.rhr:.0f}, Baseline: {self.baselines.rhr_baseline:.0f})")
        
        # Sleep check
        if 6.0 <= metrics.sleep_hours < 7.0:
            flags.append(f"Suboptimal sleep: {metrics.sleep_hours:.1f} hrs (6-7 hrs range)")
        
        # Glucose check
        if 100 < metrics.fasting_glucose <= 110:
            flags.append(f"Mildly elevated glucose: {metrics.fasting_glucose:.0f} mg/dL")
        if metrics.cgm_trend == "↓":
            flags.append(f"Downward glucose trend: {metrics.cgm_trend}")
        
        # DOMS check
        if 4 <= metrics.doms <= 5:
            flags.append(f"Moderate DOMS: {metrics.doms}/10")
        
        # Body Battery check
        if 30 <= metrics.body_battery < 50:
            flags.append(f"Moderate Body Battery: {metrics.body_battery}/100")
        
        # Recent strength session
        if metrics.recent_strength:
            flags.append("Recent strength session (<24 hrs) - elevated insulin sensitivity")
        
        return flags
    
    def get_recommendations(self, status: ReadinessStatus, metrics: Metrics) -> List[str]:
        """Get training recommendations based on readiness status"""
        if status == ReadinessStatus.GREEN:
            recs = [
                "✓ Full training clearance",
                "✓ HR zones: 118-128 bpm primary aerobic, ceiling 130-132 bpm",
                "✓ Fasted runs permitted (carry glucose)",
                "✓ Strength training permitted",
                "✓ Warmup ≥10 min, cooldown ≥5 min (non-negotiable)"
            ]
            
            # Add special notes for fasted runs
            if metrics.fasting_glucose < 85:
                recs.append("⚠ Fasting glucose <85 mg/dL - consider light pre-fuel")
            
            if metrics.recent_strength:
                recs.append("⚠ Post-strength: Monitor for nocturnal hypoglycemia, consider bedtime fueling")
            
            return recs
        
        elif status == ReadinessStatus.YELLOW:
            recs = [
                "⚠ Modified training only",
                "⚠ Reduce intensity: HR 5-10 bpm below normal (110-120 bpm range)",
                "⚠ Reduce duration: Cut planned workout by 25-50%",
                "⚠ Avoid fasted training: Pre-fuel with 15-30g carbohydrate",
                "⚠ Skip strength training: Aerobic only",
                "⚠ Extend warmup: Minimum 15 minutes",
                "⚠ Monitor closely: Check CGM every 15 minutes",
                "⚠ Carry extra glucose: Double normal amount",
                "⚠ Post-workout: Immediate glucose check, extended cooldown (10+ min)"
            ]
            return recs
        
        else:  # RED
            recs = [
                "✗ REST/RECOVERY DAY - Training contraindicated",
                "✗ No structured training",
                "✗ No strength training",
                "✓ Light activity only: Walking <2 mph if desired",
                "✓ Focus on recovery: Sleep, nutrition, stress management",
                "✓ Monitor glucose closely throughout day",
                "✓ Identify root cause of poor readiness",
                "✓ Prioritize sleep: Aim for 8+ hours",
                "✓ Consider medical evaluation if markers don't improve within 48 hours"
            ]
            return recs
    
    def check_fasted_run_safety(self, metrics: Metrics, status: ReadinessStatus) -> Tuple[bool, str]:
        """
        Check if fasted run is safe.
        
        Returns:
            Tuple of (is_safe, reason)
        """
        if status != ReadinessStatus.GREEN:
            return False, f"Readiness status is {status.value}, not GREEN"
        
        if metrics.fasting_glucose < 85:
            return False, f"Fasting glucose too low: {metrics.fasting_glucose:.0f} mg/dL (<85 threshold)"
        
        if metrics.cgm_trend in ["↓", "↓↓"]:
            return False, f"Glucose trending downward: {metrics.cgm_trend}"
        
        # Check for recent hypoglycemia would require historical data
        # For now, assume safe if current metrics are good
        
        return True, "Fasted run cleared - carry glucose and monitor every 10-15 min"
    
    def format_report(self, metrics: Metrics) -> str:
        """Generate formatted readiness report"""
        status, red_flags, yellow_flags = self.calculate(metrics)
        recommendations = self.get_recommendations(status, metrics)
        
        report = []
        report.append("=" * 70)
        report.append("PGIS DAILY READINESS REPORT")
        report.append("=" * 70)
        report.append("")
        
        # Status
        status_symbol = {"GREEN": "✓", "YELLOW": "⚠", "RED": "✗"}[status.value]
        report.append(f"READINESS STATUS: {status_symbol} {status.value}")
        report.append("")
        
        # Metrics
        report.append("CURRENT METRICS:")
        report.append(f"  HRV: {metrics.hrv:.1f} (baseline: {self.baselines.hrv_baseline:.1f})")
        report.append(f"  RHR: {metrics.rhr:.0f} bpm (baseline: {self.baselines.rhr_baseline:.0f})")
        report.append(f"  Sleep: {metrics.sleep_hours:.1f} hrs")
        report.append(f"  Fasting Glucose: {metrics.fasting_glucose:.0f} mg/dL (trend: {metrics.cgm_trend})")
        report.append(f"  DOMS: {metrics.doms}/10")
        report.append(f"  Body Battery: {metrics.body_battery}/100")
        report.append(f"  Recent Strength: {'Yes' if metrics.recent_strength else 'No'}")
        report.append(f"  Training Load (48h): {metrics.training_load_48h.upper()}")
        report.append("")
        
        # Flags
        if red_flags:
            report.append("RED FLAGS:")
            for flag in red_flags:
                report.append(f"  ✗ {flag}")
            report.append("")
        
        if yellow_flags:
            report.append("YELLOW FLAGS:")
            for flag in yellow_flags:
                report.append(f"  ⚠ {flag}")
            report.append("")
        
        # Recommendations
        report.append("RECOMMENDATIONS:")
        for rec in recommendations:
            report.append(f"  {rec}")
        report.append("")
        
        # Fasted run check if GREEN
        if status == ReadinessStatus.GREEN:
            is_safe, reason = self.check_fasted_run_safety(metrics, status)
            report.append("FASTED RUN STATUS:")
            report.append(f"  {'✓' if is_safe else '✗'} {reason}")
            report.append("")
        
        report.append("=" * 70)
        
        return "\n".join(report)


# Example usage
if __name__ == "__main__":
    # Example metrics
    example_metrics = Metrics(
        hrv=29.0,
        rhr=59.0,
        sleep_hours=7.5,
        fasting_glucose=93.0,
        doms=2,
        body_battery=77,
        cgm_trend="→",
        illness_signs=False,
        recent_strength=False,
        training_load_48h="low"
    )
    
    calculator = ReadinessCalculator()
    print(calculator.format_report(example_metrics))
