# PGIS Visual Style Guide

This document defines the visual design specifications for PGIS performance audits, infographics, and presentations.

## Color Palette

### Primary Colors
- **Background**: Dark gray to black (#1a1a1a, #0d0d0d, #000000)
- **Primary Accent**: Cyan/Turquoise (#00d9ff, #00ffff, #4dd0e1)
- **Secondary Accent**: Purple/Magenta (#9c27b0, #ba68c8, #7b1fa2)
- **Tertiary Accent**: Orange/Amber (#ff9800, #ffa726, #fb8c00)

### Status Colors
- **Green (Go)**: #4caf50, #66bb6a, #81c784
- **Yellow (Caution)**: #ffc107, #ffb300, #ffa000
- **Red (Stop)**: #f44336, #e53935, #d32f2f

### Text Colors
- **Primary Text**: White (#ffffff)
- **Secondary Text**: Light gray (#e0e0e0, #bdbdbd)
- **Emphasis Text**: Cyan (#00d9ff)
- **Clinical Notes**: Light cyan background with white text

## Typography

### Headings
- **Main Title**: Bold, uppercase, sans-serif, large (48-72pt)
- **Section Headers**: Bold, uppercase, sans-serif, medium (24-36pt)
- **Subsections**: Bold, title case, sans-serif, small (18-24pt)

### Body Text
- **Primary**: Regular, sans-serif, 14-18pt
- **Metrics/Numbers**: Bold, large (24-48pt depending on prominence)
- **Clinical Notes**: Regular, 14-16pt in bordered box

### Font Families
- Primary: Arial, Helvetica, or similar clean sans-serif
- Monospace for data: Courier New, Consolas (for tabular data)

## Layout Principles

### Page Structure
- **Full-bleed backgrounds**: Dark backgrounds extend to edges
- **Generous whitespace**: Don't overcrowd information
- **Clear hierarchy**: Most important information largest and highest
- **Grid-based**: Align elements to invisible grid for clean appearance

### Section Organization
1. **Title/Header Area**: Top 15-20% of page
2. **Main Content**: Middle 60-70% divided into 2-4 sections
3. **Footer/Attribution**: Bottom 5-10%

### Content Sections
- **Left-Right Split**: Common for "Audit" vs "Recommendations"
- **Quadrant Layout**: Four equal sections for multiple metrics
- **Single Focus**: One large central element with supporting details

## Visual Elements

### Icons and Graphics
- **Style**: Line art, simple, high contrast
- **Color**: Cyan or white outlines on dark background
- **Size**: Consistent sizing within same category
- **Common Icons**:
  - CGM/Glucose: Monitor/screen with number
  - Heart Rate: Heart symbol or pulse line
  - Sleep: Moon and/or bed
  - Strength: Dumbbell or barbell
  - Running: Runner silhouette
  - Body Battery: Battery icon with charge level
  - HRV: Waveform or heart with variability indicator

### Anatomical Imagery
- **Usage**: Background or accent elements
- **Style**: 3D rendered muscles, semi-transparent
- **Placement**: Header areas or behind text (low opacity)
- **Purpose**: Reinforce clinical/physiological focus

### Data Visualization
- **Tables**: Clean lines, alternating row colors (subtle), bold headers
- **Comparison Tables**: "Actual" vs "Optimized" side-by-side
- **Trend Arrows**: ↑ ↓ → for glucose trends and changes
- **Progress Bars**: Horizontal bars for Body Battery, recovery metrics
- **Gauges**: Semicircular gauges for readiness status

### Borders and Containers
- **Clinical Note Boxes**: Cyan or purple border, 2-3px, rounded corners
- **Metric Containers**: Subtle borders or background color change
- **Section Dividers**: Thin lines (1px) in light gray or cyan

## Infographic Components

### Performance Audit Section
**Layout**: Left side or top half

**Elements**:
- **Metabolic Status**: Large CGM reading with icon
- **Volume/Duration**: Workout stats with icons
- **Recovery Metrics**: Sleep, Body Battery, HRV
- **Clinical Note Box**: Key observation in bordered container

**Visual Treatment**:
- Icons in cyan
- Numbers in large bold white
- Labels in smaller gray text
- Clinical note in cyan-bordered box

### Optimization Strategy Section
**Layout**: Right side or bottom half

**Elements**:
- **Target Recommendations**: Specific numeric goals
- **Exercise Modifications**: Visual indicators (✓ and ✗)
- **Timing Adjustments**: Clock icons with recommendations
- **Comparison Table**: Actual vs Optimized

**Visual Treatment**:
- Green checkmarks for recommended actions
- Red X marks for actions to avoid
- Orange/amber for timing-related items
- Table with clear column headers

### Comparison Tables
**Structure**:
```
| METRIC              | ACTUAL        | OPTIMIZED TARGET |
|---------------------|---------------|------------------|
| [Metric Name]       | [Actual Value]| [Target Value]   |
```

**Styling**:
- Header row: Bold, cyan or purple background
- Actual column: White text, may have yellow/red tint if suboptimal
- Optimized column: White text, green tint
- Borders: Thin lines in light gray

## Presentation Slides

### Title Slide
**Content**:
- Main title: "CLINICAL PERFORMANCE AUDIT"
- Subtitle: Focus area (e.g., "STRENGTH & METABOLIC CONTROL")
- Subject: "DR. ONYEIJE"
- Session Date
- Objective
- Status

**Visual**:
- Anatomical imagery in background (low opacity)
- White text on dark background
- Purple accent for subtitle
- Clean horizontal lines separating sections

### Data Slides
**Content**:
- Screenshot of Garmin/Dexcom (left side)
- Key metrics extracted and highlighted (right side)
- Clinical note at bottom

**Visual**:
- Actual screenshot at 50-60% width
- Metrics in large cyan numbers
- Icons accompanying each metric
- Clinical note in bordered box

### Infographic Slides
**Content**:
- Full hybrid performance audit layout
- Session audit + optimization strategy
- Comparison table
- Visual indicators and icons

**Visual**:
- Follow infographic component guidelines above
- Balance left/right or top/bottom
- Generous spacing between sections

### Summary Slides
**Content**:
- Key takeaways (3-5 bullet points)
- Action items
- Next session preview

**Visual**:
- Larger text for readability
- Checkmarks or numbered list
- Cyan or purple accent color for emphasis

## Screenshot Integration

### Garmin Screenshots
**Treatment**:
- Include as-is (don't crop excessively)
- May add border or drop shadow for separation
- Highlight specific metrics with arrows or circles in cyan
- Place on left side with extracted data on right

### Dexcom/CGM Screenshots
**Treatment**:
- Show glucose graph with time range visible
- Highlight specific events (meals, workouts) with annotations
- Include trend arrow and current reading
- May overlay icons for context (running, sleeping, eating)

### Placement Guidelines
- Screenshots should occupy 40-60% of slide/section
- Always pair with interpreted data or clinical note
- Maintain aspect ratio (don't distort)
- Use consistent sizing across presentation

## Readiness Status Visualization

### Green Status
- **Primary Color**: Green (#4caf50)
- **Icon**: Checkmark or thumbs up
- **Text**: "FULL TRAINING CLEARANCE" or "GREEN LIGHT"
- **Visual Treatment**: Green border or background tint

### Yellow Status
- **Primary Color**: Yellow/Amber (#ffc107)
- **Icon**: Warning triangle or caution sign
- **Text**: "MODIFIED TRAINING" or "YELLOW LIGHT"
- **Visual Treatment**: Yellow border or background tint

### Red Status
- **Primary Color**: Red (#f44336)
- **Icon**: Stop sign or X mark
- **Text**: "REST/RECOVERY DAY" or "RED LIGHT"
- **Visual Treatment**: Red border or background tint

### Status Display Format
```
[Large Status Icon]
[Status Text in Bold]
[Brief explanation in smaller text]
[Specific recommendations below]
```

## Metric Display Standards

### Glucose
- **Format**: "XX mg/dL" with trend arrow
- **Color**: Green (70-120), Yellow (120-140 or 60-70), Red (<60 or >140)
- **Icon**: CGM monitor or droplet

### Heart Rate
- **Format**: "XXX bpm"
- **Color**: Cyan for display, green/yellow/red for zone compliance
- **Icon**: Heart or pulse wave

### HRV
- **Format**: "XX ms" or "XX (Garmin scale)"
- **Color**: Green (baseline ±10%), Yellow (±10-15%), Red (>15% deviation)
- **Icon**: Heart with variability wave

### Sleep
- **Format**: "X.X hrs" or "XX min"
- **Color**: Green (≥7hrs), Yellow (6-7hrs), Red (<6hrs)
- **Icon**: Moon, bed, or sleep symbol

### Body Battery
- **Format**: "XX/100" or "XX%"
- **Color**: Green (≥50), Yellow (30-49), Red (<30)
- **Icon**: Battery with fill level

### DOMS
- **Format**: "X/10"
- **Color**: Green (≤3), Yellow (4-5), Red (>5)
- **Icon**: Muscle or soreness indicator

## Export Formats

### Slide Presentations
- **Format**: PDF or PPTX
- **Resolution**: 1920x1080 (16:9 aspect ratio)
- **File Naming**: `YYYYMMDD-PGIS_[Type].pdf` (e.g., `20260218-PGIS_Performance_audit.pdf`)

### Infographics
- **Format**: PNG or PDF
- **Resolution**: 1920x1080 or 2560x1440 for high detail
- **File Naming**: `infographic_YYYYMMDD.png`

### Audio Summaries
- **Format**: MP3
- **Quality**: 192 kbps or higher
- **File Naming**: `YYYYMMDD-PGIS_audio_summary.mp3`

## Accessibility Considerations

- **Contrast**: Maintain high contrast (white text on dark background)
- **Font Size**: Minimum 14pt for body text, larger for metrics
- **Color Independence**: Don't rely solely on color to convey information (use icons and text)
- **Clear Hierarchy**: Visual hierarchy should be obvious even in grayscale

## Design Tools and Implementation

When generating PGIS visuals:
1. Use HTML/CSS for slide-based presentations with Chart.js for data viz
2. Use Python with Matplotlib/Plotly for static infographics
3. Maintain consistent styling across all output formats
4. Reference this guide for all color, typography, and layout decisions
5. Prioritize clarity and clinical precision over decorative elements
