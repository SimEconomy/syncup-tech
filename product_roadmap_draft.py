import pandas as pd

# Load the market research data
data = pd.read_csv('market_research_data.csv')

# Extract the top 5 requested features
requested_features = data['feature'].value_counts().head(5)

# Initialize the product roadmap
from syncup.product_roadmap import ProductRoadmap
if not hasattr(ProductRoadmap, 'roadmap'):
    ProductRoadmap.roadmap = []

# Draft the product roadmap based on the top 5 requested features
for feature in requested_features.index:
    ProductRoadmap.roadmap.append({'feature': feature, 'priority': requested_features[feature]})

# Save the draft to a file
with open('product_roadmap_draft.json', 'w') as roadmap_file:
    roadmap_file.write(str(ProductRoadmap.roadmap))