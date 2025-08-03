# Language Extinction Risk: A Data-Driven Analysis

This project analyzes global language extinction risk using linguistic typology data and Sustainable Development Goals (SDG) indicators. By combining insights from the World Atlas of Language Structures (WALS) and SDG performance metrics, we identify patterns in language vulnerability and correlate linguistic features with extinction risk factors. Additionally, we implement an interactive dashboard to visualize the data, which we hope will benefit future studies.
![dashboard](plots/dashboard_overview.png)

## 🎯 Project Goal

To develop a predictive model that identifies languages at high risk of extinction by analyzing correlations between linguistic characteristics, regional factors, and sustainable development indicators. This research aims to inform language preservation policies and prioritize documentation efforts for the world's most endangered languages.

## 📊 Dataset Overview

### Primary Data Sources
- **WALS (World Atlas of Language Structures)**: Comprehensive typological database covering 2,679+ languages
- **Sustainable Development Index 2000-2022**: Country-level SDG performance metrics across 17 goals
- **Enriched Language Data**: 192 features per language including phonology, morphology, syntax, and semantics

### Key Variables
- **Linguistic Features**: Phoneme inventories, word order patterns, morphological complexity, tone systems
- **Geographic Data**: Macro-regions, language families, speaker communities
- **SDG Metrics**: Education quality, inequality indices, economic development indicators

## 🔍 Analysis Pipeline

### 1. Language Endangerment Scoring
We developed a weighted endangerment score based on:
- **Community Size** (40%): Languages with small speaker populations
- **Phonological Complexity** (35%): Complex consonant/vowel inventories and tone systems
- **Typological Rarity** (10%): Uncommon word order patterns
- **Regional Pressure** (15%): High language density areas

### 2. Clustering Analysis
- **K-means clustering** to identify country groups based on SDG performance
- **Principal Component Analysis (PCA)** for dimensionality reduction
- **Elbow method** to determine optimal cluster count

### 3. Correlation Analysis
- **Feature-endangerment relationships**: How linguistic characteristics correlate with extinction risk
- **Regional vulnerability patterns**: Geographic distribution of endangered languages
- **SDG-endangerment correlations**: Impact of development indicators on language preservation

## 📈 Key Findings

### Counterintuitive Discovery: Development Paradox
**Higher SDG performance correlates with increased language endangerment**, particularly in education (Goal 4). This suggests that standardized education systems may inadvertently accelerate language loss by promoting dominant languages.

![SDG-Endangerment Correlation](clustering_Mar27/outputs/sdg_endangerment_correlation.png)

### Geographic Vulnerability Hotspots
- **South America**: Lowest proportion of safe languages (~40%)
- **Papunesia**: Highest proportion of severely endangered languages
- **Australia**: Majority of languages classified as vulnerable

![Regional Endangerment](clustering_Mar27/outputs/endangerment_by_region.png)

### Linguistic Risk Factors
Languages with these characteristics show significantly higher extinction risk:
- **Rare word orders**: OVS, VSO, VOS patterns (vs. common SOV/SVO)
- **Complex phonology**: Large consonant inventories, complex tone systems
- **Small speaker communities**: Languages with <5 related languages in genus

![Feature-Endangerment Correlation](clustering_Mar27/outputs/feature_endangerment_correlation.png)

### Language Family Patterns
Particularly vulnerable families:
- **Trans-New Guinea**: 65%+ endangered languages
- **Eastern Sudanic**: High internal variation but severe endangerment
- **Austro-Asiatic**: Significant proportion of vulnerable languages

![Family Endangerment](clustering_Mar27/outputs/endangerment_by_family.png)

## 🗺️ Interactive World Map

Access our interactive dashboard to explore language endangerment patterns globally:
- **Country-level SDG performance** vs. language diversity
- **Regional clustering** of development patterns
- **Time-series analysis** of SDG trends (2000-2022)

[Launch Interactive Map](world_map_Mar27/dashboard_v2.htm)

## 📁 Project Structure

```
├── clustering_Mar27/           # Language endangerment analysis
│   ├── analyse.py             # Main analysis pipeline
│   ├── outputs/               # Generated visualizations
│   │   ├── endangerment_by_region.png
│   │   ├── endangerment_by_family.png
│   │   ├── feature_endangerment_correlation.png
│   │   └── sdg_endangerment_correlation.png
│   └── language_endangerment_results.csv
├── data/                      # Raw datasets
│   ├── language.csv          # WALS language data
│   └── Sustainable Development Index 2000-2022.csv
├── plots/                     # Additional visualizations
│   ├── country_clusters.png  # K-means clustering results
│   ├── elbow_method.png      # Optimal cluster determination
│   ├── sdg_trends.png        # Temporal SDG analysis
│   └── regional_comparison.png
└── world_map_Mar27/          # Interactive dashboard
    └── dashboard_v2.htm
```

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn scikit-learn plotly
```

### Running the Analysis
```bash
cd clustering_Mar27
python analyse.py
```

### Viewing Results
- Generated plots: `clustering_Mar27/outputs/`
- Interactive dashboard: Open `world_map_Mar27/dashboard_v2.htm` in browser
- Processed data: `clustering_Mar27/outputs/language_endangerment_results.csv`

## 🎓 Methodology

### Endangerment Score Calculation
```python
endangerment_score = (
    small_community * 0.4 +
    consonant_complex * 0.15 +
    vowel_complex * 0.1 +
    tone_complex * 0.1 +
    rare_word_order * 0.1 +
    regional_pressure * 0.15
)
```

### Risk Categories
- **Safe**: Score < 0.25
- **Vulnerable**: 0.25 ≤ Score < 0.5
- **Endangered**: 0.5 ≤ Score < 0.75
- **Severely Endangered**: Score ≥ 0.75

## 🔮 Future Work

1. **Real-time Integration**: Connect with UNESCO Atlas of the World's Languages in Danger
2. **Predictive Modeling**: Machine learning models for extinction timeline prediction
3. **Policy Impact Analysis**: Evaluate effectiveness of language preservation programs
4. **Community Engagement**: Crowdsourced speaker population updates
5. **Multilingual NLP**: Automatic assessment of language vitality through social media analysis

## 📚 References

- Hammarström, H. et al. (2021). *Glottolog 4.5*
- Dryer, M.S. & Haspelmath, M. (2013). *The World Atlas of Language Structures*
- UNESCO (2023). *Atlas of the World's Languages in Danger*
- Sustainable Development Solutions Network (2023). *Sustainable Development Report*

## 🤝 Contributing

This project welcomes contributions in the form of:
- Additional linguistic datasets
- Improved endangerment scoring algorithms
- Validation against ground truth data
- Interactive visualization enhancements

---

**Note**: This analysis uses proxy indicators for language endangerment due to limited direct data on speaker populations and language vitality. Results should be interpreted as risk indicators rather than definitive extinction predictions.

## 🏆 Recognition

This project was awarded the **Excellent Poster Award** at **2025 Sustainability Expo Day, Georgia Tech Shenzhen Institute** for its innovative approach to analyzing language extinction risk and its potential to inform global language preservation efforts.