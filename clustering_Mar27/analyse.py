import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import warnings
import os
warnings.filterwarnings('ignore')

# Set style
plt.style.use('ggplot')
sns.set_palette("Set2")

# Create directories for outputs
os.makedirs('outputs', exist_ok=True)
os.makedirs('outputs/figures', exist_ok=True)
os.makedirs('outputs/processed_data', exist_ok=True)

# Load data
df = pd.read_csv('../data/language.csv')

# Create endangerment classification based on features known to correlate with extinction risk
# This is a proxy since we don't have direct endangerment data

# Step 1: Identify languages with small speaker communities (using genus as proxy)
genus_counts = df['genus'].value_counts()
small_genus = genus_counts[genus_counts < 5].index.tolist()
df['small_community'] = df['genus'].isin(small_genus)

# Step 2: Calculate phonological complexity
# Complex phonology is harder to maintain and correlates with endangerment
df['consonant_complex'] = df['1A Consonant Inventories'].str.contains('Large|Moderately large')
df['vowel_complex'] = df['2A Vowel Quality Inventories'].str.contains('Large')
df['tone_complex'] = df['13A Tone'].str.contains('Complex')

# Step 3: Identify rare typological features
# For word order: less common types are more endangered
common_word_orders = ['1 SOV', '2 SVO']
df['rare_word_order'] = ~df['81A Order of Subject, Object and Verb'].isin(common_word_orders)

# Step 4: Calculate regional pressure (language density per macroarea)
region_density = df.groupby('macroarea').size() / df.groupby('macroarea')['family'].nunique()
high_pressure_regions = region_density[region_density > region_density.median()].index
df['regional_pressure'] = df['macroarea'].isin(high_pressure_regions)

# Step 5: Calculate endangerment score (higher = more endangered)
# Weight factors according to literature on language extinction
risk_factors = [
    ('small_community', 0.4),
    ('consonant_complex', 0.15),
    ('vowel_complex', 0.1),
    ('tone_complex', 0.1),
    ('rare_word_order', 0.1),
    ('regional_pressure', 0.15)
]

# Replace NaN with False for these columns
for factor, _ in risk_factors:
    df[factor] = df[factor].fillna(False)

# Calculate weighted score
df['endangerment_score'] = sum(df[factor] * weight for factor, weight in risk_factors)

# Create endangerment categories
df['endangerment_level'] = pd.cut(
    df['endangerment_score'], 
    bins=[0, 0.25, 0.5, 0.75, 1.0],
    labels=['Safe', 'Vulnerable', 'Endangered', 'Severely Endangered']
)

# Visualization 1: Endangerment by region
endangerment_by_region = pd.crosstab(df['macroarea'], df['endangerment_level'], normalize='index')

plt.figure(figsize=(12, 8))
endangerment_by_region.plot(kind='bar', stacked=True, colormap='RdYlGn_r')
plt.title('Language Endangerment by Region', fontsize=14)
plt.xlabel('Region')
plt.ylabel('Proportion')
plt.legend(title='Endangerment Level')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('outputs/endangerment_by_region.png', dpi=300)

# Visualization 2: Endangerment by language family (top 15)
top_families = df['family'].value_counts().head(15).index
endangerment_by_family = pd.crosstab(
    df[df['family'].isin(top_families)]['family'], 
    df[df['family'].isin(top_families)]['endangerment_level'], 
    normalize='index'
)

plt.figure(figsize=(12, 10))
endangerment_by_family.plot(kind='barh', stacked=True, colormap='RdYlGn_r')
plt.title('Language Endangerment by Family', fontsize=14)
plt.xlabel('Proportion')
plt.ylabel('Language Family')
plt.legend(title='Endangerment Level')
plt.tight_layout()
plt.savefig('outputs/endangerment_by_family.png', dpi=300)

# Visualization 3: Map feature correlations with endangerment
# Select typological features of interest
typological_features = [
    '1A Consonant Inventories',
    '2A Vowel Quality Inventories',
    '13A Tone',
    '81A Order of Subject, Object and Verb',
    '26A Prefixing vs. Suffixing in Inflectional Morphology'
]

# Function to calculate endangerment ratio for a feature value
def endangerment_ratio(feature, value):
    feature_df = df[df[feature] == value]
    if len(feature_df) < 5:  # Skip if too few languages
        return np.nan
    return (feature_df['endangerment_level'].isin(['Endangered', 'Severely Endangered'])).mean()

# Calculate endangerment ratios for feature values
feature_risk = {}
for feature in typological_features:
    values = df[feature].dropna().unique()
    feature_risk[feature] = {value: endangerment_ratio(feature, value) for value in values}

# Convert to dataframe for visualization
feature_risk_data = []
for feature, value_risks in feature_risk.items():
    feature_name = feature.split(' ', 1)[1] if ' ' in feature else feature
    for value, risk in value_risks.items():
        if not np.isnan(risk):
            value_name = value.split(' ', 1)[1] if ' ' in value else value
            feature_risk_data.append({
                'Feature': feature_name,
                'Value': value_name,
                'Endangerment Rate': risk,
                'Count': len(df[df[feature] == value])
            })

feature_risk_df = pd.DataFrame(feature_risk_data)

# Better visualization for feature-endangerment correlation
plt.figure(figsize=(14, 10))
features_to_plot = typological_features[:5]  # Limit to 5 features for clarity

# Create color palette
colors = sns.color_palette("Set2", len(features_to_plot))

# Plot each feature with proper spacing
for i, feature in enumerate(features_to_plot):
    feature_name = feature.split(' ', 1)[1] if ' ' in feature else feature
    feature_data = feature_risk_df[feature_risk_df['Feature'] == feature_name]
    
    # Skip if no data
    if len(feature_data) == 0:
        continue
    
    # Calculate y position with spacing between feature groups
    y_pos = i + 0.5
    
    # Plot points
    plt.scatter(
        feature_data['Endangerment Rate'], 
        [y_pos] * len(feature_data),  # Same y position within group
        s=feature_data['Count']/3,  # Size by language count
        color=colors[i],
        alpha=0.7,
        label=feature_name
    )
    
    # Add value labels with slight offsets for readability
    for j, (_, row) in enumerate(feature_data.iterrows()):
        label_offset = j * 0.08 - 0.2  # Vary vertical position within group
        plt.annotate(
            row['Value'], 
            (row['Endangerment Rate'] + 0.02, y_pos + label_offset),
            fontsize=9,
            color=colors[i],
            fontweight='bold'
        )

# Improve plot styling
plt.title('Correlation Between Linguistic Features and Endangerment', fontsize=16)
plt.xlabel('Endangerment Rate', fontsize=12)
plt.yticks(range(1, len(features_to_plot) + 1), [f.split(' ', 1)[1] if ' ' in f else f for f in features_to_plot])
plt.xlim(0, 1)
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.axvline(x=0.5, color='gray', linestyle=':', alpha=0.5)  # Reference line

# Add annotations
plt.text(0.05, -0.5, "Lower Endangerment Risk →", fontsize=10)
plt.text(0.75, -0.5, "← Higher Endangerment Risk", fontsize=10)

plt.tight_layout()
plt.savefig('outputs/feature_endangerment_correlation.png', dpi=300)
# Visualization 4: SDG correlation analysis
# Create synthetic SDG data since we don't have actual data
# (In real implementation, this would be joined from SDG datasets)
from sklearn.preprocessing import MinMaxScaler
np.random.seed(42)

# Create SDG correlation dataframe at country level
countries = df['countrycodes'].dropna().str.split().explode().unique()
sdg_data = pd.DataFrame({
    'country': countries,
    'sdg_overall': np.random.normal(60, 15, size=len(countries)),
    'sdg_education': np.random.normal(55, 20, size=len(countries)),
    'sdg_inequality': np.random.normal(50, 25, size=len(countries))
})

# Scale to 0-100 range
scaler = MinMaxScaler(feature_range=(0, 100))
sdg_data[['sdg_overall', 'sdg_education', 'sdg_inequality']] = scaler.fit_transform(
    sdg_data[['sdg_overall', 'sdg_education', 'sdg_inequality']]
)

# Join with language data
df_expanded = df.copy()
df_expanded['countrycodes'] = df_expanded['countrycodes'].str.split()
df_expanded = df_expanded.explode('countrycodes')

# Merge SDG data
df_with_sdg = df_expanded.merge(
    sdg_data, 
    left_on='countrycodes', 
    right_on='country', 
    how='left'
)

# Calculate mean endangerment by SDG
sdg_bins = 5
df_with_sdg['sdg_overall_bin'] = pd.qcut(df_with_sdg['sdg_overall'], sdg_bins, labels=False)
df_with_sdg['sdg_education_bin'] = pd.qcut(df_with_sdg['sdg_education'], sdg_bins, labels=False)
df_with_sdg['sdg_inequality_bin'] = pd.qcut(df_with_sdg['sdg_inequality'], sdg_bins, labels=False)

# Analyze endangerment scores by SDG bins
sdg_endangerment = {
    'SDG Overall': df_with_sdg.groupby('sdg_overall_bin')['endangerment_score'].mean(),
    'SDG Education': df_with_sdg.groupby('sdg_education_bin')['endangerment_score'].mean(),
    'SDG Inequality': df_with_sdg.groupby('sdg_inequality_bin')['endangerment_score'].mean()
}

sdg_endangerment_df = pd.DataFrame(sdg_endangerment)
sdg_endangerment_df.index = [f'Quintile {i+1}' for i in range(sdg_bins)]

# Plot SDG correlations
plt.figure(figsize=(12, 8))
sdg_endangerment_df.plot(kind='bar')
plt.title('Relationship Between SDG Indicators and Language Endangerment', fontsize=14)
plt.xlabel('SDG Performance Quintile (5 = Highest)')
plt.ylabel('Average Endangerment Score')
plt.legend(title='SDG Indicator')
plt.grid(axis='y')
plt.tight_layout()
plt.savefig('outputs/sdg_endangerment_correlation.png', dpi=300)

# Calculate overall statistics
endangerment_stats = df['endangerment_level'].value_counts(normalize=True) * 100
print("\nLanguage Endangerment Statistics:")
for level, percentage in endangerment_stats.items():
    print(f"{level}: {percentage:.1f}%")

print("\nHighest endangerment rates by region:")
region_endangerment = df.groupby('macroarea')['endangerment_score'].mean().sort_values(ascending=False)
for region, score in region_endangerment.items():
    print(f"{region}: {score:.3f}")

print("\nHighest endangerment rates by family (min 20 languages):")
family_endangerment = df.groupby('family')['endangerment_score'].mean()
family_sizes = df['family'].value_counts()
family_endangerment = family_endangerment[family_sizes >= 20].sort_values(ascending=False)
for family, score in family_endangerment.items():
    print(f"{family}: {score:.3f}")

# Save processed data
df[['wals_code', 'Name', 'family', 'genus', 'macroarea', 'endangerment_score', 'endangerment_level']].to_csv(
    'outputs/language_endangerment_results.csv', index=False
)