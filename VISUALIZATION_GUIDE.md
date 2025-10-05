# ExoClassify Visualization Guide

## Overview

ExoClassify includes 10 interactive visualizations that provide deep insights into the Kepler exoplanet dataset.

## Visualizations Included

### Dashboard Visualizations (4)

1. **Disposition Distribution** - Pie chart showing confirmed planets, candidates, and false positives
2. **Mission Distribution** - Bar chart of candidates by mission
3. **Orbital Period vs Planetary Radius** - Scatter plot showing relationship between orbital characteristics
4. **Signal-to-Noise Distribution** - Histogram of SNR values by disposition

### Advanced Analysis (4)

5. **Stellar Temperature vs Planetary Radius** - Scatter plot exploring host star properties
6. **Confidence Score Distribution** - Overlapping histograms of confidence scores
7. **False Positive Analysis** - Bubble chart analyzing false positive patterns
8. **3D Parameter Space** - Interactive 3D visualization of key parameters

### Flux Drop Intensity (2)

9. **Confirmed Planets Flux Pattern** - Sequential flux drop measurements for confirmed planets
10. **False Positives Flux Pattern** - Sequential flux drop measurements for false positives

## Generating Visualizations

### Method 1: Using the Batch File (Windows)

```bash
# Double-click or run:
generate_viz.bat
```

### Method 2: Using Python Directly

```bash
python generate_visualizations.py
```

### What Happens

The script will:
1. Load the Kepler dataset (~5000 candidates)
2. Generate 10 visualizations using Plotly and Matplotlib
3. Save HTML files to the `visualizations/` folder
4. Create PNG images for flux drop patterns
5. Generate `summary_statistics.json` with dataset stats

**Time:** ~30-60 seconds depending on your computer

## Output Files

After running, you'll have these files in `visualizations/`:

```
visualizations/
├── target_distribution.html
├── mission_distribution.html
├── period_radius_scatter.html
├── snr_distribution.html
├── stellar_planet_properties.html
├── confidence_score_distribution.html
├── false_positive_analysis.html
├── 3d_parameter_space.html
├── confirmed_intensity.html
├── confirmed_intensity.png
├── false_positive_intensity.html
├── false_positive_intensity.png
└── summary_statistics.json
```

## Viewing Visualizations

### In the Web Application

1. Start the Flask server:
   ```bash
   python flask_app.py
   ```

2. Open your browser to: http://localhost:5000

3. Navigate to:
   - **Dashboard** section - First 4 visualizations
   - **Advanced Analysis** section - Next 4 visualizations
   - **Flux Drop Intensity** section - Final 2 visualizations

### Standalone Viewing

You can also open any `.html` file directly in your browser:

```bash
# Open in default browser (Windows)
start visualizations/target_distribution.html

# Or navigate to the file and double-click it
```

## Visualization Details

### 1. Disposition Distribution (Pie Chart)
- **Purpose**: Shows the breakdown of candidate classifications
- **Colors**: 
  - Green (#2e8b57) = Confirmed
  - Blue (#4682b4) = Candidate
  - Red (#cd5c5c) = False Positive
- **Interactive**: Hover for exact counts, click legend to filter

### 2. Mission Distribution (Bar Chart)
- **Purpose**: Shows candidates by space mission
- **Note**: Currently only Kepler data
- **Expandable**: Can include K2, TESS in future

### 3. Period vs Radius Scatter (Log Scale)
- **Purpose**: Explores relationship between orbital period and planet size
- **X-axis**: Orbital period (days) - logarithmic scale
- **Y-axis**: Planetary radius (Earth radii)
- **Color**: Disposition type
- **Interactive**: Zoom, pan, hover for details

### 4. SNR Distribution (Histogram)
- **Purpose**: Shows signal quality distribution
- **Key Insight**: Higher SNR correlates with confirmed planets
- **Bins**: 50 bins for detailed distribution
- **Overlay**: All three dispositions overlapped

### 5. Stellar Temperature vs Radius (Scatter)
- **Purpose**: Analyzes host star properties
- **X-axis**: Stellar effective temperature (Kelvin)
- **Y-axis**: Planetary radius
- **Pattern**: Shows which star types host which planet sizes

### 6. Confidence Score Distribution (Overlapping Histogram)
- **Purpose**: Shows model confidence by disposition
- **Key Insight**: Confirmed planets have higher confidence scores
- **Interactive**: Toggle dispositions on/off

### 7. False Positive Analysis (Bubble Chart)
- **Purpose**: Deep dive into false positive characteristics
- **X-axis**: Orbital period
- **Y-axis**: Transit depth
- **Bubble Size**: Signal-to-noise ratio
- **Pattern**: Helps identify false positive signatures

### 8. 3D Parameter Space (Interactive 3D)
- **Purpose**: Visualize three key parameters simultaneously
- **Axes**: Period, Radius, SNR
- **Interactive**: Rotate, zoom, pan in 3D space
- **Pattern**: Shows clustering of confirmed planets

### 9. Confirmed Flux Pattern (Line Graph)
- **Purpose**: Sequential flux drop measurements for confirmed planets
- **Color**: Green (#2e8b57)
- **Pattern**: More consistent, less erratic
- **Y-axis**: Flux drop in parts per million (ppm)

### 10. False Positive Flux Pattern (Line Graph)
- **Purpose**: Sequential flux drop measurements for false positives
- **Color**: Red (#cd5c5c)
- **Pattern**: More variable, irregular
- **Comparison**: Contrast with confirmed pattern

## Technical Details

### Technologies Used

- **Plotly**: Interactive HTML visualizations (charts 1-8)
- **Matplotlib**: Static PNG images (charts 9-10)
- **Pandas**: Data manipulation
- **NumPy**: Numerical operations

### File Sizes

- HTML files: ~500KB - 2MB each
- PNG files: ~100-200KB each
- Total: ~10-15MB for all visualizations

### Performance

- **Generation Time**: 30-60 seconds
- **Load Time**: <1 second per visualization
- **Interactive**: Smooth 60fps interactions

## Customization

### Modifying Visualizations

Edit `generate_visualizations.py` to customize:

```python
# Change colors
color_discrete_map={
    'CONFIRMED': '#your_color',
    'CANDIDATE': '#your_color',
    'FALSE POSITIVE': '#your_color'
}

# Change sample size
sample_df = df.sample(min(2000, len(df)))  # Increase from 1000

# Change plot size
plt.figure(figsize=(16, 6))  # Wider plot

# Change bins
nbins=100  # More detailed histogram
```

### Adding New Visualizations

1. Add new visualization code to `generate_visualizations.py`
2. Save as HTML: `fig.write_html(f"{VIZ_DIR}/your_viz.html")`
3. Add iframe to `index.html`:
   ```html
   <iframe src="visualizations/your_viz.html" 
           style="width: 100%; height: 400px; border: none;"></iframe>
   ```

## Troubleshooting

### Problem: Visualizations folder not found
**Solution**: Run `python generate_visualizations.py` first

### Problem: Blank visualizations in browser
**Solution**: 
1. Check Flask console for errors
2. Verify files exist in `visualizations/` folder
3. Check browser console (F12) for errors

### Problem: "Module not found" error
**Solution**: Install dependencies
```bash
pip install plotly matplotlib pandas numpy
```

### Problem: Slow generation
**Solution**: 
- Reduce sample sizes in the script
- Close other applications
- Normal for first run (imports take time)

### Problem: Images not displaying
**Solution**:
- Verify PNG files exist in `visualizations/`
- Check file permissions
- Regenerate: `python generate_visualizations.py`

## Best Practices

1. **Regenerate after data updates**: If you update the CSV, regenerate visualizations
2. **Check file sizes**: Large HTML files may load slowly
3. **Use sampling**: For large datasets, sample data for faster generation
4. **Test locally first**: Verify visualizations work before deploying
5. **Keep originals**: Don't delete the `visualizations/` folder

## Integration with Flask

The Flask app automatically serves visualizations from the `visualizations/` folder:

```python
@app.route('/visualizations/<path:filename>')
def visualizations(filename):
    return send_from_directory('visualizations', filename)
```

The HTML page loads them via iframes:

```html
<iframe src="visualizations/target_distribution.html"></iframe>
```

## Summary Statistics

The `summary_statistics.json` file contains:

```json
{
  "total_candidates": 5000,
  "confirmed_planets": 718,
  "false_positives": 398,
  "avg_period": 30.1
}
```

These stats are loaded dynamically by the web page to update the dashboard cards.

## Next Steps

1. **Generate visualizations**: Run `generate_viz.bat` or `python generate_visualizations.py`
2. **Start server**: Run `python flask_app.py`
3. **View in browser**: Open http://localhost:5000
4. **Explore**: Click through Dashboard, Advanced Analysis, and Flux Drop sections
5. **Customize**: Modify `generate_visualizations.py` to create your own visualizations

---

**Happy visualizing!** 📊✨
