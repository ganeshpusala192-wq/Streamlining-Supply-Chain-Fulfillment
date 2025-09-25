import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb

intern_eda_doc = pd.read_excel(r"C:\Users\HP\Documents\internship project\June_2024_May_2025_Transaction.xlsx")
intern_eda_doc.dtypes
intern_eda_doc.describe
intern_eda_doc.info()

#1st moment
intern_eda_doc.InvoiceQuantity.mean()
intern_eda_doc.InvoiceQuantity.median()
intern_eda_doc.InvoiceQuantity.mode()


#2nd moment
intern_eda_doc.InvoiceQuantity.var()
intern_eda_doc.InvoiceQuantity.std()
range =max(intern_eda_doc.InvoiceQuantity)-min(intern_eda_doc.InvoiceQuantity)
range

#3rd moment
plt.hist(intern_eda_doc.InvoiceQuantity)
plt.show()
sb.boxplot(intern_eda_doc.InvoiceQuantity)
plt.show()
intern_eda_doc.InvoiceQuantity.skew()

#4th moment

sb.kdeplot(intern_eda_doc.InvoiceQuantity, bw = 0.5, fill = True)
plt.show()
sb.boxplot(intern_eda_doc.InvoiceQuantity)
plt.show()

intern_eda_doc.InvoiceQuantity.kurt()

plt.scatter(x = intern_eda_doc['ItemGrams'], y = intern_eda_doc['ItemNetWeight'])#Check if grams relate to net weight 
plt.show()

plt.scatter(x = intern_eda_doc['ItemNetWeight'], y = intern_eda_doc['Rate']) #Check if heavier items are costlier
plt.show()


intern_eda_doc.corr()
sb.heatmap(intern_eda_doc.corr(), annot=True, cmap='coolwarm')
plt.show()

#type casting

help(intern_eda_doc.astype)
intern_eda_doc['ItemNetWeight']= pd.to_numeric(intern_eda_doc['ItemNetWeight'],errors='coerce')
intern_eda_doc.ItemNetWeight = intern_eda_doc.ItemNetWeight.astype('float64')


intern_eda_doc['ItemGrams']= pd.to_numeric(intern_eda_doc['ItemGrams'],errors='coerce')
intern_eda_doc.ItemGrams = intern_eda_doc.ItemGrams.astype('float64')


intern_eda_doc['Quantity']= pd.to_numeric(intern_eda_doc['Quantity'],errors='coerce')
intern_eda_doc['Quantity'] = intern_eda_doc['Quantity'].fillna(0).astype('int64')

intern_eda_doc['Rate']= pd.to_numeric(intern_eda_doc['Rate'],errors='coerce')
intern_eda_doc.Rate = intern_eda_doc.Rate.astype('float64')

intern_eda_doc.dtypes

#finding duplicates

duplicate = intern_eda_doc.duplicated()
duplicate
sum(duplicate)
duplicate = intern_eda_doc.duplicated(keep = 'last')


#outliner analysis
#sb.boxplot(intern_eda_doc.ItemNetWeight)
#sb.boxplot(intern_eda_doc.ItemGrams)
#sb.boxplot(intern_eda_doc.Quantity)
#sb.boxplot(intern_eda_doc.InvoiceQuantity)
#sb.boxplot(intern_eda_doc.Rate)

IQR = intern_eda_doc['InvoiceQuantity'].quantile(0.75) - intern_eda_doc['InvoiceQuantity'].quantile(0.25)

IQR = intern_eda_doc['ItemNetWeight'].quantile(0.75) - intern_eda_doc['ItemNetWeight'].quantile(0.25)

IQR = intern_eda_doc['ItemGrams'].quantile(0.75) - intern_eda_doc['ItemGrams'].quantile(0.25)

IQR = intern_eda_doc['Quantity'].quantile(0.75) - intern_eda_doc['Quantity'].quantile(0.25)

IQR = intern_eda_doc['Rate'].quantile(0.75) - intern_eda_doc['Rate'].quantile(0.25)

lower_limit = intern_eda_doc['InvoiceQuantity'].quantile(0.25) - (IQR * 1.5)
upper_limit = intern_eda_doc['InvoiceQuantity'].quantile(0.75) + (IQR * 1.5)

lower_limit = intern_eda_doc['ItemNetWeight'].quantile(0.25) - (IQR * 1.5)
upper_limit = intern_eda_doc['ItemNetWeight'].quantile(0.75) + (IQR * 1.5)

lower_limit = intern_eda_doc['ItemGrams'].quantile(0.25) - (IQR * 1.5)
upper_limit = intern_eda_doc['ItemGrams'].quantile(0.75) + (IQR * 1.5)

lower_limit = intern_eda_doc['Quantity'].quantile(0.25) - (IQR * 1.5)
upper_limit = intern_eda_doc['Quantity'].quantile(0.75) + (IQR * 1.5)

lower_limit = intern_eda_doc['Rate'].quantile(0.25) - (IQR * 1.5)
upper_limit = intern_eda_doc['Rate'].quantile(0.75) + (IQR * 1.5)

outliers_df = np.where(intern_eda_doc.InvoiceQuantity > upper_limit, True, np.where(intern_eda_doc.InvoiceQuantity < lower_limit, True, False))
df_out = intern_eda_doc.loc[outliers_df, ]
df_trimmed = intern_eda_doc.loc[~(outliers_df), ]
intern_eda_doc.shape, df_trimmed.shape
sb.boxplot(df_trimmed.InvoiceQuantity)

outliers_df = np.where(intern_eda_doc.ItemNetWeight > upper_limit, True, np.where(intern_eda_doc.ItemNetWeight < lower_limit, True, False))
df_out = intern_eda_doc.loc[outliers_df, ]
df_trimmed = intern_eda_doc.loc[~(outliers_df), ]
intern_eda_doc.shape, df_trimmed.shape
sb.boxplot(df_trimmed.ItemNetWeight)

outliers_df = np.where(intern_eda_doc.ItemGrams > upper_limit, True, np.where(intern_eda_doc.ItemGrams < lower_limit, True, False))
df_out = intern_eda_doc.loc[outliers_df, ]
df_trimmed = intern_eda_doc.loc[~(outliers_df), ]
intern_eda_doc.shape, df_trimmed.shape
sb.boxplot(df_trimmed.ItemGrams)

outliers_df = np.where(intern_eda_doc.Quantity > upper_limit, True, np.where(intern_eda_doc.Quantity < lower_limit, True, False))
df_out = intern_eda_doc.loc[outliers_df, ]
df_trimmed = intern_eda_doc.loc[~(outliers_df), ]
intern_eda_doc.shape, df_trimmed.shape
sb.boxplot(df_trimmed.Quantity)

outliers_df = np.where(intern_eda_doc.Rate > upper_limit, True, np.where(intern_eda_doc.Rate < lower_limit, True, False))
df_out = intern_eda_doc.loc[outliers_df, ]
df_trimmed = intern_eda_doc.loc[~(outliers_df), ]
intern_eda_doc.shape, df_trimmed.shape
sb.boxplot(df_trimmed.Rate)

#missing values

intern_eda_doc.isna().sum()
from sklearn.impute import SimpleImputer
mean_imputer = SimpleImputer(missing_values = np.nan, strategy = 'mean')
df_trimmed['InvoiceQuantity']= pd.DataFrame(mean_imputer.fit_transform(df_trimmed[['InvoiceQuantity']]))
df_trimmed['InvoiceQuantity'].isna().sum()


#from sklearn.impute import SimpleImputer
mean_imputer = SimpleImputer(missing_values = np.nan, strategy = 'mean')
df_trimmed['ItemNetWeight']= pd.DataFrame(mean_imputer.fit_transform(df_trimmed[['ItemNetWeight']]))
df_trimmed['ItemNetWeight'].isna().sum()
df_trimmed.isna().sum()

mean_imputer = SimpleImputer(missing_values = np.nan, strategy = 'median')
df_trimmed['ItemGrams']= pd.DataFrame(mean_imputer.fit_transform(df_trimmed[['ItemGrams']]))
df_trimmed['ItemGrams'].isna().sum()

mean_imputer = SimpleImputer(missing_values = np.nan, strategy = 'mean')
df_trimmed['Quantity']= pd.DataFrame(mean_imputer.fit_transform(df_trimmed[['Quantity']]))
df_trimmed['Quantity'].isna().sum()

mean_imputer = SimpleImputer(missing_values = np.nan, strategy = 'mean')
df_trimmed['Rate']= pd.DataFrame(mean_imputer.fit_transform(df_trimmed[['Rate']]))
df_trimmed['Rate'].isna().sum()

df_trimmed.isna().sum()

#1st moment
df_trimmed.InvoiceQuantity.mean()
df_trimmed.InvoiceQuantity.median()
df_trimmed.InvoiceQuantity.mode()

df_trimmed.ItemNetWeight.mean()
df_trimmed.ItemNetWeight.median()
df_trimmed.ItemNetWeight.mode()

df_trimmed.ItemGrams.mean()
df_trimmed.ItemGrams.median()
df_trimmed.ItemGrams.mode()

df_trimmed.Quantity.mean()
df_trimmed.Quantity.median()
df_trimmed.Quantity.mode()
     
df_trimmed.Rate.mean()
df_trimmed.Rate.median()
df_trimmed.Rate.mode()


#2nd moment
df_trimmed.InvoiceQuantity.var()
df_trimmed.InvoiceQuantity.std()
range =max(df_trimmed.InvoiceQuantity)-min(df_trimmed.InvoiceQuantity)
range

df_trimmed.ItemNetWeight.var()
df_trimmed.ItemNetWeight.std()
range =max(df_trimmed.ItemNetWeight)-min(df_trimmed.ItemNetWeight)
range

df_trimmed.ItemGrams.var()
df_trimmed.ItemGrams.std()
range =max(df_trimmed.ItemGrams)-min(df_trimmed.ItemGrams)
range

df_trimmed.Quantity.var()
df_trimmed.Quantity.std()
range =max(df_trimmed.Quantity)-min(df_trimmed.Quantity)
range

df_trimmed.Rate.var()
df_trimmed.Rate.std()
range =max(df_trimmed.Rate)-min(df_trimmed.Rate)
range

#3rd moment
plt.hist(df_trimmed.InvoiceQuantity)
plt.show()
sb.boxplot(df_trimmed.InvoiceQuantity)
plt.show()
df_trimmed.InvoiceQuantity.skew()

plt.hist(df_trimmed.ItemNetWeight)
plt.show()
sb.boxplot(df_trimmed.ItemNetWeight)
plt.show()
df_trimmed.ItemNetWeight.skew()

plt.hist(df_trimmed.ItemGrams)
plt.show()
sb.boxplot(df_trimmed.ItemGrams)
plt.show()
df_trimmed.ItemGrams.skew()

plt.hist(df_trimmed.Quantity)
plt.show()
sb.boxplot(df_trimmed.Quantity)
plt.show()
df_trimmed.Quantity.skew()

plt.hist(df_trimmed.Rate)
plt.show()
sb.boxplot(df_trimmed.Rate)
plt.show()
df_trimmed.Rate.skew()

#4th moment


sb.kdeplot(data=df_trimmed, x= 'ItemNetWeight', y='Rate', fill=True)
plt.show()
sb.boxplot(df_trimmed.InvoiceQuantity)
plt.show()
df_trimmed.InvoiceQuantity.kurt()

sb.boxplot(df_trimmed.ItemNetWeight)
plt.show()
df_trimmed.ItemNetWeight.kurt()

sb.boxplot(df_trimmed.Quantity)
plt.show()
df_trimmed.Quantity.kurt()

sb.boxplot(df_trimmed.ItemGrams)
plt.show()
df_trimmed.ItemGrams.kurt()

sb.boxplot(df_trimmed.Rate)
plt.show()
df_trimmed.Rate.kurt()

plt.scatter(x = df_trimmed['ItemGrams'], y = df_trimmed['ItemNetWeight'])#Check if grams relate to net weight 
plt.show()

plt.scatter(x = df_trimmed['ItemNetWeight'], y = df_trimmed['Rate']) #Check if heavier items are costlier
plt.show()

df_trimmed.dtypes
corr = df_trimmed.corr()
sb.heatmap(corr, annot=True, cmap='coolwarm')
plt.show()
