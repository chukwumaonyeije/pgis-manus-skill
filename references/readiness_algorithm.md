# PGIS Readiness Algorithm

The Performance Glycemic Intelligence System (PGIS) uses a traffic light model (GREEN/YELLOW/RED) to gate daily training decisions. This algorithm integrates multiple physiological markers to prevent overtraining, hypoglycemia, and injury while optimizing metabolic adaptation.

## Decision Gates

### GREEN (Full Training Clearance)
All systems are optimal for planned training. Proceed with scheduled workout at full intensity.

**Criteria** (ALL must be met):
- HRV within 10% of your baseline
- RHR within 5 bpm of your baseline
- Sleep ≥7 hours
- Fasting glucose stable and <100 mg/dL (adjust based on your target)
- DOMS ≤3/10
- Body Battery ≥50
- No signs of illness or infection
- CGM trend stable or favorable

**Training Authorization**:
- Full intensity workout as planned
- HR zones: Your prescribed aerobic zone and training ceiling
- Fasted runs permitted (with glucose carried)
- Strength training permitted

### YELLOW (Modified Training)
One or more markers indicate suboptimal readiness. Training is permitted but must be modified to reduce physiological stress.

**Criteria** (ANY of the following):
- HRV ↓ 10-15% from baseline
- RHR ↑ 5-8 bpm from baseline
- Sleep 6-7 hours
- Fasting glucose mildly unstable (100-110 mg/dL or minor trend concerns)
- DOMS 4-5/10
- Body Battery 30-49
- CGM showing downward trend without hypoglycemia risk
- Recent strength session (<24 hrs) with elevated insulin sensitivity

**Training Modifications**:
- Reduce intensity: Keep HR 5-10 bpm below normal training zone
- Reduce duration: Cut planned workout by 25-50%
- Avoid fasted training: Pre-fuel with 15-30g carbohydrate
- Skip strength training: Aerobic only
- Extend warmup: Minimum 15 minutes instead of 10
- Monitor closely: Check CGM every 15 minutes during workout
- Carry extra glucose: Double normal amount

**Post-Workout Requirements**:
- Immediate glucose check
- Extended cooldown (10+ minutes)
- Post-workout fueling within 30 minutes
- Monitor overnight glucose if evening session

### RED (Rest/Recovery Day)
Physiological markers indicate high risk of injury, overtraining, or metabolic crisis. Training is contraindicated.

**Criteria** (ANY of the following):
- HRV ↓ >15% from baseline
- RHR ↑ >8 bpm from baseline
- Sleep <6 hours
- Fasting glucose unstable or >110 mg/dL with concerning trend
- DOMS >5/10
- Body Battery <30
- Signs of illness (fever, malaise, infection)
- CGM showing hypoglycemia risk or severe instability
- Acute injury or pain

**Mandatory Actions**:
- Complete rest or very light activity only (walking <2 mph)
- No structured training
- No strength training
- Focus on recovery: sleep, nutrition, stress management
- Monitor glucose closely throughout day
- Identify root cause of poor readiness

**Recovery Strategies**:
- Prioritize sleep: Aim for 8+ hours
- Optimize nutrition: Ensure adequate protein and micronutrients
- Manage stress: Meditation, breathwork, gentle mobility
- Address glucose instability: Review recent diet and training load
- Consider medical evaluation if markers don't improve within 48 hours

## Special Modifiers

### Post-Strength Session Hypoglycemia Risk
After strength training sessions, insulin sensitivity increases significantly, raising overnight hypoglycemia risk.

**Timing**: 12-24 hours post-strength session

**Indicators**:
- Strength session completed within last 24 hours
- Evening or nighttime hours approaching
- CGM trending downward
- Body Battery >70 (confirming good adaptation but high glucose disposal)

**Interventions**:
- Bedtime fueling: 20-30g complex carbohydrate + 10-15g protein
- Set CGM low alert to 75 mg/dL (instead of usual 70 mg/dL)
- Keep fast-acting glucose at bedside
- Consider reduced training intensity next day if overnight low occurred

### Fasted Run Safety Protocol
Fasted runs are preferred for metabolic adaptation but require careful glucose monitoring.

**Pre-Run Requirements**:
- Fasting glucose >85 mg/dL
- CGM trend stable or upward (→ or ↑)
- No recent hypoglycemia (<12 hours)
- GREEN readiness status
- Glucose carried (minimum 30g fast-acting)

**During Run Monitoring**:
- Check CGM every 10-15 minutes
- Abort if glucose <75 mg/dL or rapid downward trend (↓↓)
- Consume 15g glucose if <80 mg/dL
- Keep HR strictly in your prescribed aerobic zone (lower end if glucose dropping)

**Abort Criteria**:
- Glucose <70 mg/dL
- Rapid drop (>2 mg/dL per minute)
- Symptoms of hypoglycemia (shakiness, confusion, weakness)
- CGM loss of signal

## HR Ceiling Enforcement

Regardless of readiness status, HR must never exceed age-adjusted ceilings during base-building phase.

**Absolute Limits (Customize Based on Your Profile)**:
- Primary aerobic training: [Your prescribed zone]
- Maximum ceiling for base work: [Your training ceiling]
- Brief spikes acceptable during warmup/cooldown: <30 seconds above ceiling

**Enforcement Strategy**:
- Use device HR alerts set to your ceiling
- Slow pace immediately if HR exceeds primary zone
- Walk if HR exceeds ceiling
- End workout if unable to keep HR below ceiling

**Rationale**:
- Age-adjusted training reduces inflammatory stress
- Autonomic balance preservation prioritized over pace
- Connective tissue protection during base-building
- Glycemic stability improves with consistent Zone 2 training

## Post-Workout Glycemic Stability Assessment

Post-workout glucose response is a critical marker of metabolic adaptation and training appropriateness.

**Optimal Response** (GREEN):
- Glucose remains stable or increases slightly during workout
- Post-workout glucose 90-120 mg/dL
- Return to baseline within 2 hours
- No hypoglycemia in subsequent 12 hours
- Body Battery recovers to >70 within 24 hours

**Suboptimal Response** (YELLOW):
- Glucose drops during workout but stays >75 mg/dL
- Post-workout glucose 75-90 mg/dL
- Delayed return to baseline (2-4 hours)
- Mild overnight low (65-75 mg/dL) without symptoms
- Body Battery recovers to 50-70 within 24 hours

**Poor Response** (RED):
- Glucose drops to <75 mg/dL during workout
- Post-workout glucose <75 mg/dL
- Prolonged hypoglycemia or severe instability
- Symptomatic overnight low (<65 mg/dL)
- Body Battery remains <50 at 24 hours post-workout

**Adjustments Based on Response**:
- GREEN: Continue current training approach
- YELLOW: Reduce intensity or duration next session, ensure pre-fueling
- RED: Take additional recovery day, review fueling strategy, consider medical consultation

## Training Load Integration

Training load from prior 48 hours must be factored into readiness assessment.

**High Load Indicators** (past 48 hours):
- 2+ structured workouts
- 1+ strength session
- Total training time >3 hours
- Any workout with HR >130 bpm sustained

**Load-Based Adjustments**:
- If high load + YELLOW markers → treat as RED
- If high load + GREEN markers → proceed with caution, monitor closely
- If high load + strength session → mandatory YELLOW modifications for next aerobic session

## Algorithm Summary Flowchart

```
START → Collect Metrics (HRV, RHR, Sleep, Glucose, DOMS, Body Battery)
  ↓
Check RED Criteria → Any RED marker present?
  ↓ YES → REST DAY (implement recovery strategies)
  ↓ NO
Check YELLOW Criteria → Any YELLOW marker present?
  ↓ YES → MODIFIED TRAINING (reduce intensity/duration)
  ↓ NO
Check GREEN Criteria → All GREEN markers present?
  ↓ YES → Check Special Modifiers
      ↓
      Post-Strength Risk? → YES → Implement hypoglycemia prevention
      ↓ NO
      Fasted Run Planned? → YES → Verify safety protocol
      ↓ NO
      → FULL TRAINING CLEARANCE
  ↓ NO → Default to YELLOW (modified training)
```

## Clinical Notes

This algorithm is designed for endurance athletes managing Type 2 diabetes. Key principles:

1. **Conservative by design**: When in doubt, downgrade readiness status
2. **Hypoglycemia prevention**: Primary safety concern given diabetes and fasted training
3. **Autonomic balance**: HRV and RHR are leading indicators of overtraining
4. **Connective tissue protection**: Age-60 recovery profile requires progressive loading
5. **Metabolic optimization**: Glycemic stability is both a goal and a constraint
6. **Long-term focus**: Prioritize durability and longevity over short-term performance

The algorithm should be applied daily, ideally upon waking after reviewing overnight CGM data and morning metrics from Garmin.
