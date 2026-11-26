import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("data.csv")
# print(df.head())
# print(df.info())
# print(df.columns.tolist())

#Data Cleaning
#column names have extra spaces or , or - will be replaced by _
df.columns = df.columns.str.strip().str.replace(' ', '_')
# print(df.columns.tolist())
df=df.drop_duplicates()
# print(df.info())
#converting Price column to float
df['Price'] = df['Price'].str.replace('$', '').str.replace(',', '').astype(float)
df['Rate_per_sqft']=df['Rate_per_sqft'].str.replace('$', '').str.replace(',', '').astype(float)
print(df.info())
#Question 1: Which locality has costliest flat
locality_costliest = df.loc[df['Price'].idxmax(), 'Locality']
print("The locality with the costliest flat is:", locality_costliest)
#Question 2: Which is costliest flat in dataset in terms of price?
costliest_flat = df.loc[df['Price'].idxmax()]
print("The costliest flat in the dataset is:")
print(costliest_flat)
#Question3: Which locality has highest average price?
locality_highest_avg_price = df.groupby('Locality')['Price'].mean().idxmax()
print("The locality with the highest average price is:", locality_highest_avg_price)
#Question 4: Which locality has highest rate per sqft?
locality_highest_rate_per_sqft = df.groupby('Locality')['Rate_per_sqft'].mean().idxmax()
print("The locality with the highest rate per sqft is:", locality_highest_rate_per_sqft)
#Question 5: Does ready to move properties cost more than under construction properties?
ready_to_move_avg_price = df[df['Status'] == 'Ready to move']['Price'].mean()
under_construction_avg_price = df[df['Status'] == 'Under Construction']['Price'].mean()
if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready to move properties cost more than under construction properties.")
else:
    print("Under construction properties cost more than ready to move properties.") 
#Question 6: Do RERA approved properties command a price premium?
rera_approved_avg_price = df[df['RERA_Approval'] == 'Approved by RERA']['Price'].mean()

non_rera_approved_avg_price = df[df['RERA_Approval'] == 'Not approved by RERA']['Price'].mean()

if rera_approved_avg_price > non_rera_approved_avg_price:
    print("RERA approved properties command a price premium.")
else:
    print("RERA approved properties do not command a price premium.")

#Question7: How does area (sqft) impact property price?
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Area', y='Price')
plt.show()
print("Not much impact of area on price")
#Question 8: Which BHK configuration is the most expensive on average?
bhk_expensive = df.groupby('BHK_Count')['Rate_per_sqft'].mean().idxmax()
print("The BHK configuration with the highest average price is:", bhk_expensive)

#Question 9:Which property type (Apartment, Floor, Plot) is the costliest?
property_type_costliest = df.groupby('Property_Type')['Rate_per_sqft'].mean().idxmax()
print("The property type with the highest average price is:", property_type_costliest)

#Question 10: Do certain builders or companies consistently price higher?
builder_expensive = df.groupby('Company_Name')['Rate_per_sqft'].mean().idxmax()
# List of top 5 builders with highest average price
top_5_builders = df.groupby('Company_Name')['Rate_per_sqft'].mean().nlargest(5)
print("Top 5 builders with the highest average price:")
print(top_5_builders)
#Are larger homes always more expensive per square foot?
sns.scatterplot(data=df, x='Area', y='Rate_per_sqft')
plt.title('Area vs Rate per sqft')
plt.xlabel('Area')
plt.ylabel('Rate per sqft')
plt.show()  