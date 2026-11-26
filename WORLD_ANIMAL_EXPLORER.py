import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('penguins')
df = df.dropna()
print("First 5 rows:")
print(df.head())
print("\n Info on dataset:")
print(df.info())
print("\n description about dataset:")
print(df.describe())
print("\n All unique species:")
print(df['species'].unique())
print("\n All unique islands:")
print(df['island'].unique())

#Part 2 - histogram
sns.histplot(data=df,x='body_mass_g',bins=20,color='steelblue')
plt.title("Histogram of penguin dataset")
plt.xlabel('Body_mass_g')
plt.ylabel('Number of penguins')
plt.show()

sns.histplot(data=df,x='flipper_length_mm',bins=10,color='steelblue')
plt.title("Histogram of penguin dataset")
plt.xlabel('Flipperlength')
plt.ylabel('Number of penguins')
plt.show()

#Part 3- KDE plot
sns.kdeplot(data=df,x='flipper_length_mm',hue='species',fill=True)
plt.title("KDE plot of flipper length distribution")
plt.xlabel("Flipper length")
plt.ylabel("Number of penguins")
plt.show()

sns.histplot(data=df,x='flipper_length_mm',kde=True,color='coral')
plt.xlabel("Flipper length")
plt.ylabel("Number of penguins")
plt.show()

#Part 4 - scatterplot
sns.scatterplot(data=df,x='flipper_length_mm',y='body_mass_g',hue='species')
plt.title("Scatter plot")
plt.xlabel('Flipper length')
plt.ylabel('body mass')
plt.show()

#Part 5 - Heatmap
corr = df.corr(numeric_only=True)
print(corr)
sns.heatmap(data=corr,annot=True,cmap='coolwarm')
plt.title("Heatmap")
plt.show()