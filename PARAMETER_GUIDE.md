# ExoClassify Parameter Guide

## The 6 Model Features Explained

The Random Forest classifier uses exactly **6 engineered features** to distinguish confirmed exoplanets from false positives. This guide explains each parameter in detail.

---

## 1. 🌟 Flux Drop (log_flux_drop)

### What it is
The logarithm (base 10) of the transit depth measured in parts per million (ppm).

### Physical Meaning
How much starlight is blocked when the planet passes in front of its star. Bigger drops indicate larger planets blocking more light.

### Formula
```
log_flux_drop = log₁₀(flux_drop_ppm + 1)
```

### Typical Values
- **Earth-like planet**: 84 ppm (log ≈ 1.92)
- **Neptune-like planet**: 500-2000 ppm (log ≈ 2.7-3.3)
- **Jupiter-like planet**: 10,000 ppm (log ≈ 4.0)

### Input Range
- **Minimum**: 10 ppm (very small planet or large star)
- **Maximum**: 50,000 ppm (very large planet or small star)
- **Recommended**: 100-10,000 ppm

### Tips
- Larger values → larger planets
- Very small values (<50 ppm) are hard to detect reliably
- Very large values (>20,000 ppm) might indicate stellar eclipses

---

## 2. ⚖️ Depth per Duration (depth_per_dur)

### What it is
The ratio of transit depth to transit duration.

### Physical Meaning
A "shape" proxy for the transit light curve. Short, deep events score high; long, shallow ones score low. This helps distinguish planetary transits from other phenomena.

### Formula
```
depth_per_dur = flux_drop_ppm / (duration_hours + 1e-6)
```

### Typical Values
- **Fast, deep transit**: 1000 ppm / 2 hours = 500
- **Normal transit**: 1000 ppm / 3 hours = 333
- **Slow, shallow transit**: 100 ppm / 5 hours = 20

### What it tells us
- High ratio: Short, deep → possibly a planet
- Low ratio: Long, shallow → possibly a grazing binary or artifact

---

## 3. 🎯 Impact Parameter (impact)

### What it is
The impact parameter **b** describes the geometry of the transit path across the stellar disk.

### Physical Meaning
- **b = 0**: Planet passes directly through the star's center (central transit)
- **b = 1**: Planet just grazes the edge of the star (grazing transit)

### Input Range
- **Minimum**: 0.0 (perfectly central)
- **Maximum**: 1.0 (grazing edge)
- **Typical**: 0.0-0.5

### Why it matters
Grazing transits (b ≈ 1) are more likely to be mimicked by:
- Background eclipsing binaries
- Blended stellar systems
- Instrumental artifacts

### Recommendations
- **0.0-0.3**: Central transit (good for planet detection)
- **0.3-0.7**: Moderate impact (acceptable)
- **0.7-1.0**: Grazing transit (suspicious, likely false positive)

---

## 4. 🔄 Even-Odd Flag (even_odd)

### What it is
A binary flag indicating whether there's a depth mismatch between even and odd numbered transits.

### Physical Meaning
For a real planet, all transits should have the same depth. A mismatch between alternate transits is a **classic sign of a background eclipsing binary** instead of a planet.

### Values
- **0**: No mismatch detected (good sign)
- **1**: Mismatch detected (bad sign)

### Why it matters
Eclipsing binary stars have two different eclipse depths:
- Primary eclipse: Smaller star passes in front of larger star (deep)
- Secondary eclipse: Larger star passes in front of smaller star (shallow)

If we mistake a binary for a planet, we'll see alternating depths.

### Recommendations
- **0**: Consistent transits → likely a real planet
- **1**: Inconsistent transits → likely a false positive

---

## 5. 📡 Signal-to-Noise Ratio (snr)

### What it is
The detection signal-to-noise ratio, measuring how strong and clear the transit signal is compared to background noise.

### Physical Meaning
Higher SNR means:
- More trustworthy detection
- Less likely to be noise or artifacts
- More confident classification

### Typical Values
- **SNR < 10**: Weak signal, low confidence
- **SNR 10-20**: Moderate signal
- **SNR 20-50**: Strong signal
- **SNR > 50**: Very strong signal

### Input Range
- **Minimum**: 5 (barely detectable)
- **Maximum**: 1000 (extremely strong)
- **Recommended**: 15-100

### Why it matters
SNR is often the **most important feature** for the classifier. Low SNR signals are much more likely to be false positives.

### Recommendations
- **SNR < 10**: High risk of false positive
- **SNR 10-20**: Moderate confidence
- **SNR > 20**: Good confidence
- **SNR > 50**: Very high confidence

---

## 6. ⭐ Stellar Radius (st_rad)

### What it is
The radius of the host star measured in solar radii (R☉).

### Physical Meaning
The star's size affects:
- Transit depth (same planet → deeper transit on smaller star)
- Transit duration (larger star → longer transit)
- Planet radius calculation

### Typical Values
- **0.5 R☉**: Small red dwarf (M-type star)
- **1.0 R☉**: Sun-like star (G-type star)
- **1.5 R☉**: Slightly larger star (F-type star)
- **2.0+ R☉**: Large star (A-type or evolved star)

### Input Range
- **Minimum**: 0.1 R☉ (very small star)
- **Maximum**: 10 R☉ (giant star)
- **Typical**: 0.5-2.0 R☉

### Why it matters
Combined with transit depth, stellar radius determines the actual planet radius:
```
Planet_radius ∝ Star_radius × √(transit_depth)
```

### Recommendations
- **0.5-1.5 R☉**: Most common range for planet-hosting stars
- **< 0.5 R☉**: Small stars (M-dwarfs) - planets easier to detect
- **> 2.0 R☉**: Large stars - planets harder to detect

---

## 🎯 Example Scenarios

### Scenario 1: Ideal Earth-like Planet
```
Flux Drop:      1000 ppm     (Earth-sized planet)
Duration:       3.0 hours    (Moderate transit)
Impact:         0.2          (Central transit)
Even-Odd:       0            (No mismatch)
SNR:            35           (Strong signal)
Stellar Radius: 1.0 R☉       (Sun-like star)

→ Expected: CONFIRMED with high confidence (>80%)
```

### Scenario 2: Jupiter-like Hot Jupiter
```
Flux Drop:      10000 ppm    (Large planet)
Duration:       2.5 hours    (Short period)
Impact:         0.1          (Very central)
Even-Odd:       0            (No mismatch)
SNR:            100          (Very strong signal)
Stellar Radius: 1.2 R☉       (Slightly larger star)

→ Expected: CONFIRMED with very high confidence (>90%)
```

### Scenario 3: Suspicious False Positive
```
Flux Drop:      500 ppm      (Moderate depth)
Duration:       4.0 hours    (Long transit)
Impact:         0.85         (Grazing!)
Even-Odd:       1            (Mismatch detected!)
SNR:            12           (Weak signal)
Stellar Radius: 1.0 R☉       (Sun-like star)

→ Expected: FALSE POSITIVE with high confidence
```

### Scenario 4: Marginal Candidate
```
Flux Drop:      200 ppm      (Small planet)
Duration:       2.0 hours    (Short transit)
Impact:         0.5          (Moderate)
Even-Odd:       0            (No mismatch)
SNR:            15           (Moderate signal)
Stellar Radius: 0.8 R☉       (Smaller star)

→ Expected: Uncertain, moderate confidence either way
```

---

## 🔬 Feature Importance

Based on the Random Forest model, typical feature importance ranking:

1. **SNR** (30-40%) - Most important
2. **log_flux_drop** (20-30%)
3. **depth_per_dur** (15-20%)
4. **even_odd** (10-15%)
5. **impact** (5-10%)
6. **st_rad** (5-10%)

**Note**: Importance varies by dataset and model training.

---

## 💡 Tips for Classification

### For High Confidence CONFIRMED:
- ✅ High SNR (>30)
- ✅ Central transit (impact < 0.3)
- ✅ No even-odd mismatch (flag = 0)
- ✅ Reasonable depth (100-10000 ppm)
- ✅ Moderate duration (1-10 hours)

### Red Flags for FALSE POSITIVE:
- ⚠️ Low SNR (<15)
- ⚠️ Grazing transit (impact > 0.7)
- ⚠️ Even-odd mismatch (flag = 1)
- ⚠️ Extreme depth (<50 or >20000 ppm)
- ⚠️ Very long duration (>15 hours)

### Uncertain Cases:
- Moderate SNR (15-25)
- Moderate impact (0.3-0.7)
- Small depth (<200 ppm)
- No clear red flags but no strong positives

---

## 📊 Parameter Correlations

### Positive Correlations (good for planets):
- High SNR + Central transit
- Moderate depth + Moderate duration
- No even-odd mismatch + High SNR

### Negative Correlations (bad for planets):
- Grazing transit + Even-odd mismatch
- Low SNR + Extreme depth
- Very long duration + Shallow depth

---

## 🎓 Learning More

To understand these parameters better:
1. Try different combinations in the web interface
2. Compare confirmed planets vs false positives
3. Observe how confidence changes with each parameter
4. Read about transit photometry and the Kepler mission

---

**Remember**: The model uses all 6 features together. No single parameter determines the outcome - it's the combination that matters!

Happy exoplanet hunting! 🚀🪐
