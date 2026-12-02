import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('planets')
df = df.dropna()
print("First 5 rows:")
print(df.head())
print("\n Info on dataset:")
print(df.info())
print("\n description about dataset:")
print(df.describe())

#Part 2 - histogram
sns.histplot(data=df,x='orbital_period',bins=20,color='steelblue')
plt.title("Histogram")
plt.xlabel('Orbital period')
plt.ylabel('Number')
plt.show()

#Part 3- KDE plot
sns.kdeplot(data=df,x='orbital_period',fill=True)
plt.title("KDE plot")
plt.xlabel("orbital_period")
plt.ylabel("Number")
plt.show()

sns.histplot(data=df,x='orbital_period',kde=True,color='coral')
plt.xlabel("orbital_period")
plt.ylabel("Number")
plt.show()

#Part 4 - scatterplot
sns.scatterplot(data=df,x='orbital_period',y='distance',hue='method')
plt.title("Scatter plot")
plt.xlabel('orbital_period')
plt.ylabel('distance')
plt.show()

#Part 5 - Heatmap
corr = df.corr(numeric_only=True)
print(corr)
sns.heatmap(data=corr,annot=True,cmap='coolwarm')
plt.title("Heatmap")
plt.show()