import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

# Load the data
df = pd.read_csv('Bigmart Sales Data.csv')

print("Dataset Overview:")
print(df.head())
print(f"\nDataset shape: {df.shape}")
print(f"\nColumn names: {df.columns.tolist()}")

# Check for missing values in Item_Weight and Item_Outlet_Sales
print(f"\nMissing values in Item_Weight: {df['Item_Weight'].isna().sum()}")
print(f"Missing values in Item_Outlet_Sales: {df['Item_Outlet_Sales'].isna().sum()}")

# Remove rows with missing Item_Weight
df_clean = df.dropna(subset=['Item_Weight', 'Item_Outlet_Sales'])
print(f"\nDataset shape after removing missing values: {df_clean.shape}")

# Basic statistics
print("\n" + "="*60)
print("STATISTICAL SUMMARY")
print("="*60)
print(f"\nItem_Weight statistics:")
print(df_clean['Item_Weight'].describe())
print(f"\nItem_Outlet_Sales statistics:")
print(df_clean['Item_Outlet_Sales'].describe())

# Calculate correlation
correlation = df_clean['Item_Weight'].corr(df_clean['Item_Outlet_Sales'])
print(f"\nCorrelation between Item_Weight and Item_Outlet_Sales: {correlation:.4f}")

# Prepare data for linear regression
X = df_clean[['Item_Weight']].values
y = df_clean['Item_Outlet_Sales'].values

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)
y_train_pred = model.predict(X_train)

# Model evaluation
print("\n" + "="*60)
print("LINEAR REGRESSION MODEL RESULTS")
print("="*60)
print(f"\nModel Equation: Sales = {model.intercept_:.4f} + {model.coef_[0]:.4f} * Weight")
print(f"\nTraining Set Performance:")
print(f"  R² Score: {r2_score(y_train, y_train_pred):.4f}")
print(f"  RMSE: {np.sqrt(mean_squared_error(y_train, y_train_pred)):.4f}")
print(f"  MAE: {mean_absolute_error(y_train, y_train_pred):.4f}")

print(f"\nTest Set Performance:")
print(f"  R² Score: {r2_score(y_test, y_pred):.4f}")
print(f"  RMSE: {np.sqrt(mean_squared_error(y_test, y_pred)):.4f}")
print(f"  MAE: {mean_absolute_error(y_test, y_pred):.4f}")

# Predictions for different item weights
print("\n" + "="*60)
print("SALES PREDICTIONS FOR DIFFERENT ITEM WEIGHTS")
print("="*60)
sample_weights = [5, 10, 15, 20]
for weight in sample_weights:
    predicted_sales = model.predict([[weight]])[0]
    print(f"  Item Weight: {weight:2d} kg -> Predicted Sales: ${predicted_sales:,.2f}")

# Create visualization - Regression plot only
plt.figure(figsize=(12, 8))

# All data with regression line
X_range = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
y_range_pred = model.predict(X_range)
plt.scatter(X, y, alpha=0.4, s=30, label='Data points', color='blue')
plt.plot(X_range, y_range_pred, color='red', linewidth=3, label='Regression line')
plt.xlabel('Item Weight (kg)', fontsize=12)
plt.ylabel('Item Outlet Sales ($)', fontsize=12)
plt.title('Linear Regression: Item Weight vs Outlet Sales', fontsize=14, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('item_weight_vs_sales_regression.png', dpi=300, bbox_inches='tight')
print("\n" + "="*60)
print("Visualization saved as 'item_weight_vs_sales_regression.png'")
print("="*60)
plt.show()

# Additional analysis: Group by weight ranges
print("\n" + "="*60)
print("AVERAGE SALES BY WEIGHT RANGE")
print("="*60)
df_clean['Weight_Range'] = pd.cut(df_clean['Item_Weight'], 
                                   bins=[0, 8, 12, 16, 25], 
                                   labels=['Light (0-8kg)', 'Medium (8-12kg)', 
                                          'Heavy (12-16kg)', 'Very Heavy (16kg+)'])
weight_analysis = df_clean.groupby('Weight_Range')['Item_Outlet_Sales'].agg(['mean', 'median', 'count'])
print(weight_analysis)
