import numpy as np
import pandas as pd
import openpyxl as pxl
df = pd.read_excel('D:\\python code\\test_data.xlsx')
print(df.head())


df['Salary (INR)']=df['Salary (INR)']/10
print(df.head())
print('Missing values in each column:')
print(df.isnull().sum())
## group wise mean and median imputation for missing values
df['Salary (INR)'] = df['Salary (INR)'].fillna(df.groupby('Department')['Salary (INR)'].transform('mean'))
df['Performance Rating'] = df['Performance Rating'].fillna(df.groupby('Department')['Performance Rating'].transform('median'))

df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.fillna(df.mean(numeric_only=True), inplace=True)

## drop duplicates
df.drop_duplicates(inplace=True)

## replace negative salary with mean
df['Salary (INR)']= np.where(df['Salary (INR)']<0, df['Salary (INR)'].mean(), df['Salary (INR)'])

salary_mean= df['Salary (INR)'].mean()
salary_std=df['Salary (INR)'].std()
lower_bound=salary_mean-(3*salary_std)
upper_bound=salary_mean+(3*salary_std)

## remove rows with salary outside 3 standard deviation range

df=df[(df['Salary (INR)']>=lower_bound) & (df['Salary (INR)']<=upper_bound)]

## Adding some more features

## capitalize the first letter of each name
df['City'] = df['City'].str.title()



df.to_excel('D:\\python code\\cleaned_data.xlsx', index=False)




print("Data cleaning completed. Cleaned data saved to 'cleaned_data.xlsx'.")