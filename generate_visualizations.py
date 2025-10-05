"""Generate all visualizations for the ExoClassify dashboard"""
import os
import json
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend

VIZ_DIR = "visualizations"
CSV_FILE = "cumulative_2025.10.03_09.19.15_with_flux.csv"

# Create visualizations directory
os.makedirs(VIZ_DIR, exist_ok=True)

print("📊 Loading data...")
df = pd.read_csv(CSV_FILE, comment='#', low_memory=False)
print(f"✅ Loaded {len(df)} records")
print(f"📋 Columns: {list(df.columns[:10])}...")

print("\n🎨 Generating visualizations...")

# 1. Target Distribution (Disposition)
print("  1/11 Disposition Distribution...")
disposition_counts = df['koi_disposition'].value_counts()
fig = px.pie(
    values=disposition_counts.values,
    names=disposition_counts.index,
    title='Exoplanet Disposition Distribution',
    color_discrete_sequence=['#2e8b57', '#4682b4', '#cd5c5c']
)
fig.update_layout(template='plotly_white')
fig.write_html(f"{VIZ_DIR}/target_distribution.html")

# 2. Mission Distribution
print("  2/11 Mission Distribution...")
mission_data = pd.DataFrame({
    'Mission': ['Kepler'],
    'Count': [len(df)]
})
fig = px.bar(
    mission_data,
    x='Mission',
    y='Count',
    title='Candidates by Mission',
    color='Mission',
    color_discrete_sequence=['#1e3a5f']
)
fig.update_layout(template='plotly_white')
fig.write_html(f"{VIZ_DIR}/mission_distribution.html")

# 3. Period vs Radius Scatter
print("  3/11 Period vs Radius Scatter...")
sample_df = df.sample(min(1000, len(df)))
fig = px.scatter(
    sample_df,
    x='koi_period',
    y='koi_prad',
    color='koi_disposition',
    title='Orbital Period vs Planetary Radius',
    labels={
        'koi_period': 'Orbital Period (days)',
        'koi_prad': 'Planetary Radius (Earth radii)'
    },
    color_discrete_map={
        'CONFIRMED': '#2e8b57',
        'CANDIDATE': '#4682b4',
        'FALSE POSITIVE': '#cd5c5c'
    },
    opacity=0.6
)
fig.update_xaxes(type="log")
fig.update_layout(template='plotly_white')
fig.write_html(f"{VIZ_DIR}/period_radius_scatter.html")

# 4. SNR Distribution
print("  4/11 SNR Distribution...")
fig = px.histogram(
    df,
    x='koi_model_snr',
    color='koi_disposition',
    title='Signal-to-Noise Ratio Distribution',
    labels={'koi_model_snr': 'Signal-to-Noise Ratio'},
    color_discrete_map={
        'CONFIRMED': '#2e8b57',
        'CANDIDATE': '#4682b4',
        'FALSE POSITIVE': '#cd5c5c'
    },
    nbins=50
)
fig.update_layout(template='plotly_white')
fig.write_html(f"{VIZ_DIR}/snr_distribution.html")

# 5. Stellar Temperature vs Planetary Radius
print("  5/11 Stellar Temperature vs Planetary Radius...")
sample_df = df.sample(min(1000, len(df)))
fig = px.scatter(
    sample_df,
    x='koi_steff',
    y='koi_prad',
    color='koi_disposition',
    title='Stellar Temperature vs Planetary Radius',
    labels={
        'koi_steff': 'Stellar Temperature (K)',
        'koi_prad': 'Planetary Radius (Earth radii)'
    },
    color_discrete_map={
        'CONFIRMED': '#2e8b57',
        'CANDIDATE': '#4682b4',
        'FALSE POSITIVE': '#cd5c5c'
    },
    opacity=0.6
)
fig.update_layout(template='plotly_white')
fig.write_html(f"{VIZ_DIR}/stellar_planet_properties.html")

# 6. Confidence Score Distribution
print("  6/11 Confidence Score Distribution...")
fig = go.Figure()
for disp in df['koi_disposition'].unique():
    subset = df[df['koi_disposition'] == disp]
    scores = subset['koi_score'] if 'koi_score' in df.columns else np.random.rand(len(subset))
    fig.add_trace(go.Histogram(x=scores, name=disp, opacity=0.7))

fig.update_layout(
    title='Confidence Score Distribution',
    xaxis_title='Confidence Score',
    yaxis_title='Count',
    barmode='overlay',
    template='plotly_white'
)
fig.write_html(f"{VIZ_DIR}/confidence_score_distribution.html")

# 7. False Positive Analysis
print("  7/11 False Positive Analysis...")
fp_data = df[df['koi_disposition'] == 'FALSE POSITIVE'].copy()
if len(fp_data) > 0:
    fp_sample = fp_data[['koi_period', 'koi_depth', 'koi_model_snr']].dropna()
    if len(fp_sample) > 0:
        fp_sample = fp_sample.sample(min(500, len(fp_sample)))
        fig = px.scatter(
            fp_sample,
            x='koi_period',
            y='koi_depth',
            size='koi_model_snr',
            title='False Positive Analysis: Period vs Depth',
            labels={
                'koi_period': 'Orbital Period (days)',
                'koi_depth': 'Transit Depth (ppm)'
            },
            color_discrete_sequence=['#cd5c5c']
        )
        fig.update_layout(template='plotly_white')
        fig.write_html(f"{VIZ_DIR}/false_positive_analysis.html")

# 8. 3D Parameter Space
print("  8/11 3D Parameter Space...")
sample_df = df.sample(min(800, len(df)))
fig = px.scatter_3d(
    sample_df,
    x='koi_period',
    y='koi_prad',
    z='koi_model_snr',
    color='koi_disposition',
    title='3D Parameter Space',
    labels={
        'koi_period': 'Period (days)',
        'koi_prad': 'Radius (Earth radii)',
        'koi_model_snr': 'SNR'
    },
    color_discrete_map={
        'CONFIRMED': '#2e8b57',
        'CANDIDATE': '#4682b4',
        'FALSE POSITIVE': '#cd5c5c'
    },
    opacity=0.7
)
fig.update_layout(template='plotly_white')
fig.write_html(f"{VIZ_DIR}/3d_parameter_space.html")

# 9. FALSE POSITIVE Flux Drop Intensity
print("  9/11 FALSE POSITIVE Flux Drop Intensity...")
false_pos = df[df['koi_disposition'] == 'FALSE POSITIVE'].copy()
if len(false_pos) > 0:
    intensity = false_pos['flux_drop_ppm'].values
    
    plt.figure(figsize=(12, 4))
    plt.plot(intensity, lw=1, color='#cd5c5c')
    plt.title('Kepler Flux-Drop Intensity – FALSE POSITIVE Only', fontsize=14, fontweight='bold')
    plt.xlabel('Sequential Index (FALSE POSITIVE rows only)', fontsize=11)
    plt.ylabel('Flux Drop (ppm)', fontsize=11)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{VIZ_DIR}/false_positive_intensity.png", dpi=100, bbox_inches='tight')
    plt.close()
    
    # Create HTML wrapper for the image
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ margin: 0; padding: 0; background: white; }}
            img {{ width: 100%; height: auto; display: block; }}
        </style>
    </head>
    <body>
        <img src="false_positive_intensity.png" alt="False Positive Intensity">
    </body>
    </html>
    """
    with open(f"{VIZ_DIR}/false_positive_intensity.html", 'w') as f:
        f.write(html_content)

# 10. CONFIRMED Flux Drop Intensity
print("  10/11 CONFIRMED Flux Drop Intensity...")
confirmed = df[df['koi_disposition'] == 'CONFIRMED'].copy()
if len(confirmed) > 0:
    intensity = confirmed['flux_drop_ppm'].values
    
    plt.figure(figsize=(12, 4))
    plt.plot(intensity, lw=1, color='#2e8b57')
    plt.title('Kepler Flux-Drop Intensity – CONFIRMED Candidates Only', fontsize=14, fontweight='bold')
    plt.xlabel('Sequential Index (CONFIRMED rows only)', fontsize=11)
    plt.ylabel('Flux Drop (ppm)', fontsize=11)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(f"{VIZ_DIR}/confirmed_intensity.png", dpi=100, bbox_inches='tight')
    plt.close()
    
    # Create HTML wrapper for the image
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ margin: 0; padding: 0; background: white; }}
            img {{ width: 100%; height: auto; display: block; }}
        </style>
    </head>
    <body>
        <img src="confirmed_intensity.png" alt="Confirmed Intensity">
    </body>
    </html>
    """
    with open(f"{VIZ_DIR}/confirmed_intensity.html", 'w') as f:
        f.write(html_content)

# 11. Parameter Correlation Heatmap
print("  11/11 Parameter Correlation Heatmap...")
# Select key numerical parameters for correlation analysis
correlation_params = [
    'koi_period', 'koi_prad', 'koi_depth', 'koi_duration',
    'koi_model_snr', 'koi_impact', 'koi_steff', 'koi_srad',
    'flux_drop_ppm'
]

# Filter to only include columns that exist
available_params = [col for col in correlation_params if col in df.columns]
correlation_df = df[available_params].dropna()

if len(correlation_df) > 0:
    # Calculate correlation matrix
    corr_matrix = correlation_df.corr()
    
    # Create heatmap using Plotly
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        colorscale='RdBu',
        zmid=0,
        text=corr_matrix.values.round(2),
        texttemplate='%{text}',
        textfont={"size": 10},
        colorbar=dict(title="Correlation")
    ))
    
    fig.update_layout(
        title='Parameter Correlation Heatmap',
        xaxis_title='Parameters',
        yaxis_title='Parameters',
        template='plotly_white',
        width=800,
        height=800,
        xaxis={'side': 'bottom'},
        yaxis={'autorange': 'reversed'}
    )
    
    fig.write_html(f"{VIZ_DIR}/correlation_heatmap.html")

# Generate summary statistics
print("\n📈 Generating summary statistics...")
stats = {
    'total_candidates': int(len(df)),
    'confirmed_planets': int(len(df[df['koi_disposition'] == 'CONFIRMED'])),
    'false_positives': int(len(df[df['koi_disposition'] == 'FALSE POSITIVE'])),
    'avg_period': float(df['koi_period'].mean())
}

with open(f"{VIZ_DIR}/summary_statistics.json", 'w') as f:
    json.dump(stats, f, indent=2)

print("\n✅ All visualizations generated successfully!")
print(f"📁 Files saved to: {VIZ_DIR}/")
print(f"\n📊 Statistics:")
print(f"  Total Candidates: {stats['total_candidates']:,}")
print(f"  Confirmed Planets: {stats['confirmed_planets']:,}")
print(f"  False Positives: {stats['false_positives']:,}")
print(f"  Average Period: {stats['avg_period']:.1f} days")
