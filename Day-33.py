# Pandas
'''Pandas is an open-source Python library used for data manipulation, data analysis, and data cleaning.'''

# Importing Pandas:
'''import pandas as pd'''

# Main Data Structures in Pandas
'''Pandas mainly provides two important data structures:
--->Series
--->DataFrame'''

# 1. Series 
'''Single column, 1-Dimensional'''
# Definition
'''A Series is a one-dimensional labeled array that can store different types of data'''
# Syntax
'''pd.Series(data, index)'''
# Example
'''import pandas as pd
s = pd.Series([72, 46, 26]) 
print(s)'''
# If we wanted to give the index name to the value then we should have to provide that index
'''import pandas as pd
s = pd.Series([72, 46, 26], index = ["a", "b", "c"]) 
print(s)'''

# 2. DataFrame
'''Rows and columns, 2-Dimensional'''
# Definition
'''A DataFrame is a two-dimensional labeled data structure that stores data in rows and columns.'''
# Syntax
'''pd.DataFrame(data)'''
# Example
'''import pandas as pd
data = {"Names" : ["Ram", "Sita"], "Ages" : [26, 46], "Marks" : [86, 54]}
df = pd.DataFrame(data)
print(df)'''
# If we wanted to give the index name to the value then we should have to provide that index
'''import pandas as pd
data = {"Names" : ["Ram", "Sita"], "Ages" : [26, 46], "Marks" : [86, 54]}
df = pd.DataFrame((data), index = ["a", "b"])
print(df)'''

# Reading the data from the csv file
# --->1) pass the file path
# import pandas as pd
# df = pd.read_csv(r"C:\Users\prasa\Downloads\data.csv")
# print(df)
#  --->2) pass the file name
# To read the data from the file we should have to create file in this folder
# import pandas as pd     
# df = pd.read_csv(r"data.csv")
# print(df)

# Data manipulation techniques:
'''1) Any missing values
2) Any duplicate values
3) Deletion of rows
4) Deletion of columns
5) Filling the none values'''

# Panda Functions

# Example
'''import pandas as pd
data = {'Name':['siri','hari','jyothi','geeta'],
        'Age':[22,27,23,21],
        'Marks':[78,72,83,94]
}
df = pd.DataFrame(data)
print(df)'''

# head used for getting no.of starting rows
'''print(df.head(2))'''

# tail used for getting no.of last rows
'''print(df.tail())'''

# shape is used for getting no.of rows and columns
'''print(df.shape)'''

# dtype is for getting data type of each column
'''print(df.dtypes)'''

# info is used for getting information(rows,columns,datatypes,memory usage) about the dataframe
'''print(df.info())'''

# describe is also same like info , but if you want to get the info like
# infromation regarding the numbers - mean, max, min, std, count, percentages
'''print(df.describe())'''

# accessing specific columns
'''print(df[['Name','Marks']])'''

# loc selects rows/columns by label (names), while iloc selects by integer position starting from 0. 
# For example, df.loc['name'] retrieves the row with label 'name', whereas df.iloc retrieves the first row regardless of its label.
# single row
'''print(df)
print()
print(df.iloc[0])'''

'''print(df.iloc[0:2])'''


# accessing files using pandas
'''import pandas as pd
df1 = pd.read_csv("data.csv")
print(df1)'''

# using pandas function in data analysis
'''print(df1.head(3))
print("________________________________")
print(df1.tail())
print("________________________________")
print(df1.shape)
print("________________________________")
print(df1.columns)
print("________________________________")
print(df1.info())'''

# accessing a file using its path
# import pandas as pd
# df1 = pd.read_csv(r"C:\Users\prasa\Downloads\data.csv")
# print(df1)

# checking whether the null values are present in the data frame or not
'''print(df1.isnull())'''

# getting number of null values
'''print(df1.isnull().sum())
        # or
print(df1.isna().sum())'''

'''df1['City']=df1['City'].fillna(0)
# df1['City']=fillna(df['City'].mean())'''

'''print(df1.isna().sum())'''

'''print(df1)'''

# deleting the null values from the dataframe
'''df1.dropna()'''

# checking for duplicate values
'''print(df1.duplicated())'''

# Statistical Functions in Pandas
'''import pandas as pd
data = {"Names" : ["Ram", "Sita"], "Ages" : [26, 46], "Marks" : [86, 54]}
df = pd.DataFrame(data)
print(df)
print(df["Marks"].sum())
print(df["Marks"].mean())
print(df["Marks"].max())
print(df["Marks"].min())
print(df["Marks"].count())'''