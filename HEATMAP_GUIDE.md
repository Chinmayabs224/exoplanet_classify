# Parameter Correlation Heatmap Guide

## Overview

The correlation heatmap is a powerful visualization that shows the relationships between all key exoplanet parameters in the dataset. It helps identify which parameters are related and how they influence each other.

## What is a Correlation Heatmap?

A correlation heatmap displays the correlation coefficients between pairs of variables as a color-coded matrix. Each cell shows how strongly two parameters are related.

### Correlation Values

- **+1.0**: Perfect positive correlation (as one increases, the other increases proportionally)
- **0.0**: No correlation (parameters are independent)
- **-1.0**: Perfect negative correlation (as one increases, the other decreases proportionally)

### Color Scheme

- **Red**: Positive correlation (darker red = stronger positive)
- **White**: No correlation (near zero)
- **Blue**: Negative correlation (darker blue = stronger negative)

## Parameters Included

The heatmap analyzes correlations between these key parameters:

1. **koi_period** - Orbital period (days)
2. **koi_prad** - Planetary radius (Earth radii)
3. **koi_depth** - Transit depth (ppm)
4. **koi_duration** - Transit duration (hours)
5. **koi_model_snr** - Signal-to-noise ratio
6. **koi_impact** - Impact parameter (0-1)
7. **koi_steff** - Stellar effective temperature (K)
8. **koi_srad** - Stellar radius (solar radii)
9. **flux_drop_ppm** - Flux drop in parts per million

## How to Read the Heatmap

### Diagonal Line
The diagonal from top-left to bottom-right always shows perfect correlation (1.0) because each parameter correlates perfectly with itself.

### Symmetry
The heatmap is symmetric across the diagonal - the correlation between A and B is the same as between B and A.

### Interactive Features
- **Hover**: See exact correlation value
- **Zoom**: Click and drag to zoom into specific areas
- **Pan**: Move around the heatmap
- **Reset**: Double-click to reset view

## Expected Correlations

### Strong Positive Correlations

#### koi_depth ↔ flux_drop_ppm
- **Expected**: ~1.0 (perfect correlation)
- **Why**: These measure the same thing (transit depth)
- **Insight**: Validates data consistency

#### koi_period ↔ koi_duration
- **Expected**: 0.5-0.8 (moderate to strong)
- **Why**: Longer orbital periods often mean longer transits
- **Physics**: Kepler's third law and transit geometry

#### koi_prad ↔ koi_depth
- **Expected**: 0.4-0.7 (moderate)
- **Why**: Larger planets block more light
- **Formula**: depth ∝ (R_planet / R_star)²

#### koi_srad ↔ koi_steff
- **Expected**: 0.3-0.6 (moderate)
- **Why**: Larger stars tend to be hotter
- **Physics**: Stellar evolution relationships

### Weak or No Correlations

#### koi_model_snr ↔ most parameters
- **Expected**: 0.0-0.3 (weak)
- **Why**: SNR depends on observational factors, not planet properties
- **Note**: Higher SNR for larger planets (koi_prad) due to deeper transits

#### koi_impact ↔ most parameters
- **Expected**: -0.2 to 0.2 (very weak)
- **Why**: Impact parameter is mostly random (orbital inclination)
- **Exception**: May correlate weakly with duration

### Negative Correlations

#### koi_impact ↔ koi_duration
- **Expected**: -0.3 to -0.5 (moderate negative)
- **Why**: Grazing transits (high impact) are shorter
- **Geometry**: Central transits cross more of the star

## Interpreting Results

### What to Look For

#### 1. Expected Correlations
Confirm that physically related parameters show expected correlations:
- Transit depth and planet size
- Orbital period and transit duration
- Stellar properties (radius and temperature)

#### 2. Unexpected Correlations
Look for surprising relationships that might indicate:
- Selection biases in the data
- Observational limitations
- New physical insights
- Data quality issues

#### 3. False Positive Indicators
Parameters that correlate strongly with false positives:
- High impact parameter (grazing transits)
- Low SNR (weak signals)
- Unusual depth/duration ratios

### Common Patterns

#### Large Planets
- Strong correlation: depth ↔ radius
- Moderate correlation: SNR ↔ radius (easier to detect)
- Weak correlation: period ↔ radius (planets at all periods)

#### Hot Jupiters
- Short periods (< 10 days)
- Large radii (> 10 Earth radii)
- Deep transits (> 5000 ppm)
- High SNR (easy to detect)

#### Earth-like Planets
- Moderate periods (100-400 days)
- Small radii (0.8-1.5 Earth radii)
- Shallow transits (< 200 ppm)
- Lower SNR (harder to detect)

## Using the Heatmap for Analysis

### 1. Data Quality Check
- Verify expected correlations exist
- Check for data entry errors (unexpected perfect correlations)
- Identify missing data patterns

### 2. Feature Selection
For machine learning:
- Highly correlated features (> 0.9) may be redundant
- Independent features (< 0.3) provide unique information
- Consider removing one of highly correlated pairs

### 3. Physical Insights
- Confirm theoretical predictions
- Discover new relationships
- Understand parameter dependencies

### 4. False Positive Detection
Look for parameter combinations that indicate false positives:
- High impact + low SNR
- Unusual depth/duration ratio
- Extreme stellar properties

## Example Interpretations

### Scenario 1: Strong depth-radius correlation (0.7)
**Interpretation**: Larger planets create deeper transits, as expected from physics.
**Action**: Use this relationship to estimate planet sizes from transit depths.

### Scenario 2: Weak SNR-period correlation (0.1)
**Interpretation**: Detection quality is independent of orbital period.
**Action**: Confirms that Kepler can detect planets at various orbital distances.

### Scenario 3: Moderate negative impact-duration correlation (-0.4)
**Interpretation**: Grazing transits are shorter than central transits.
**Action**: Use impact parameter to help validate transit duration measurements.

### Scenario 4: Unexpected strong correlation (> 0.8)
**Interpretation**: May indicate:
- Derived parameters (one calculated from the other)
- Selection bias in the data
- Physical relationship not previously recognized
**Action**: Investigate further to understand the cause.

## Technical Details

### Calculation Method
```python
# Pearson correlation coefficient
correlation = df[parameters].corr()
```

### Data Preparation
- Only numerical parameters included
- Missing values (NaN) removed
- Outliers may affect correlations

### Limitations
- Shows only linear relationships
- Doesn't imply causation
- Sensitive to outliers
- May miss non-linear relationships

## Tips for Exploration

1. **Start with the diagonal**: Verify all values are 1.0
2. **Look for patterns**: Blocks of similar colors indicate related parameter groups
3. **Check extremes**: Very high (> 0.9) or very low (< -0.9) correlations
4. **Compare dispositions**: Run separately for confirmed vs false positives
5. **Hover for details**: Get exact correlation values
6. **Screenshot insights**: Save interesting patterns for reports

## Advanced Analysis

### Correlation Thresholds

- **|r| > 0.9**: Very strong - consider removing redundant features
- **0.7 < |r| < 0.9**: Strong - important relationship
- **0.4 < |r| < 0.7**: Moderate - worth investigating
- **0.2 < |r| < 0.4**: Weak - minor relationship
- **|r| < 0.2**: Very weak - likely independent

### Statistical Significance

With 5000+ data points:
- Correlations > 0.03 are statistically significant (p < 0.05)
- Focus on correlations > 0.2 for practical significance
- Very small correlations may be statistically significant but not meaningful

## Integration with Classification

### Feature Engineering
Use correlation insights to create better features:
- Combine highly correlated parameters
- Create ratios of moderately correlated parameters
- Identify independent features for model diversity

### Model Interpretation
- High correlation between features may cause multicollinearity
- Independent features provide unique predictive power
- Correlation with target (disposition) indicates predictive value

## Comparison with Other Visualizations

### vs. Scatter Plots
- **Heatmap**: Shows all pairwise correlations at once
- **Scatter**: Shows detailed relationship for one pair

### vs. 3D Plots
- **Heatmap**: Can show 9+ parameters simultaneously
- **3D**: Limited to 3 parameters but shows distribution

### vs. Histograms
- **Heatmap**: Shows relationships between parameters
- **Histogram**: Shows distribution of single parameter

## Summary

The correlation heatmap is a powerful tool for:
- ✅ Understanding parameter relationships
- ✅ Validating physical expectations
- ✅ Identifying data quality issues
- ✅ Guiding feature engineering
- ✅ Discovering unexpected patterns
- ✅ Supporting scientific analysis

**Key Takeaway**: Use the heatmap to understand which parameters move together and which are independent, helping you make better predictions and deeper insights about exoplanet detection.

---

**Happy analyzing!** 📊🔥
