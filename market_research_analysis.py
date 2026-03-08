import pandas as pd

# Load the market research data
data = pd.read_csv('market_research_data.csv')

# Identify the top 5 requested features based on frequency and user feedback
top_features = data['features'].value_counts().nlargest(5)

# Save the top 5 features to a CSV file
top_features.to_csv('top_5_features.csv', index=False)