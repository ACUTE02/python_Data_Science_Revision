import pandas as pd
import numpy as np
# data = {
#     'Name': ['John', 'Anna', 'Peter', 'Linda'],
#     'Age': [28, 34, 29, 42],
#     'City': ['New York', 'Paris', 'Berlin', 'London'],
#     'Salary': [65000, 70000, 62000, 85000]
# }
# df = pd.DataFrame(data)
# print(df)

# data_list = [
#     ['John', 28, 'New York', 65000],
#     ['Anna', 34, 'Paris', 70000],
#     ['Peter', 29, 'Berlin', 62000],
#     ['Linda', 42, 'London', 85000]
# ]
# df2 = pd.DataFrame(data_list)
# columns = ["Name","Age","City","Salary"]
# df2 = pd.DataFrame(data_list,columns =columns,index=[11,22,33,44])

# df2["Gender"]=["M","F","M","F"]
# print(df2)
# print(df2[["City","Salary"]])

'''DROP'''
# df2.drop("Gender",axis=1,inplace=True)
# print(df2)

'''selecting rows'and column row wise phele'''
# print(df2.loc[[11,22],["City","Salary"]])
# print(df2.loc[[33,44],["City","Salary","Name"]])
# same working nut slicing and taking out from start row and end row ans same for column
# print(df2.loc[11:22,"City":"Salary"])
# print(df2.loc[33:44,"City":"Salary"])
# df object.iloc[<start row index>:<end row index >,<start column index >: <end column index>]

'''condition statement'''
# print(df2[(df2["Age"]>32) & (df2["City"]=="Paris")])


'''MISIING VALUES'''
# data = {
#     'A': [1, 2, np.nan, 4, 5],
#     'B': [1, 2, 3, 4, 5],
#     'C': [1, 2, 3, np.nan, np.nan],
#     'D': [1, np.nan, np.nan, np.nan, 5]
# }
# df = pd.DataFrame(data,index=[1,2,3,4,5])
# print(df)
# print(df.isna().sum()) # each colmn m kitni nan value hai 
# print(df.isna().any()) # kya ek bhi nan value hai ek column hai 
# print()
'''Removing NAN values ROW Based inplace=True'''
# print(df.dropna())
# print(df.dropna(thresh=3))
# print()
'''Fill wo colunm wise hota hai '''
# print(df.fillna(0))
# print()
# v={'A':20,'B':30,'C':40,'D':50}
# print(df.fillna(value=v))
# print()
# print(df.fillna(df.mean()))

'''mergerging and joining concatenation '''

# employees = pd.DataFrame({
#     'employee_id': [1, 2, 3, 4, 5],
#     'name': ['John', 'Anna', 'Peter', 'Linda', 'Bob'],
#     'department': ['HR', 'IT', 'Finance', 'IT', 'HR']
# })

# DataFrame 2: Salary information
# salaries = pd.DataFrame({
#     'employee_id': [1, 2, 3, 6, 7],
#     'salary': [60000, 80000, 65000, 70000, 90000],
#     'bonus': [5000, 10000, 7000, 8000, 12000]
# })
# print(employees)
# print()
# print(salaries)
# print()
# print(pd.merge(employees,salaries,on='employee_id',how ='inner')) 
# default inner hota means employee_id ke aandar jo hai common part lekar kar join karna 
# outer wahi sabko employee_id ko join kar dega 
# print()
# print(pd.merge(employees,salaries,on="employee_id",how="outer"))
# print()
# print(pd.merge(employees,salaries,on="employee_id",how="left"))
# print()
# print(pd.merge(employees,salaries,on="employee_id",how="right"))



'''conccantenation'''
# df1 = pd.DataFrame({
#     'A': ['A0', 'A1', 'A2'],
#     'B': ['B0', 'B1', 'B2'],
#     'C': ['C0', 'C1', 'C2']
# })

# df2 = pd.DataFrame({
#     'A': ['A3', 'A4', 'A5'],
#     'B': ['B3', 'B4', 'B5'],
#     'C': ['C3', 'C4', 'C5']
# })
# print(df1)
# print()
# print(df2)
# print(pd.concat([df1,df2]))
# print()
# print(pd.concat([df2,df1]))
# print()
# print(pd.concat([df1,df2],axis=1))


'''joining'''
# df1 = pd.DataFrame({
#     'name': ['Alice', 'Bob', 'Charlie']
# }, index=[1, 2, 3])

# Second DataFrame
# df2 = pd.DataFrame({
#     'score': [85, 90, 75]
# }, index=[2, 3, 4])
# print(df1)
# print()
# print(df2)

# print(df1.join(df2))
# print()
# print(df1.join(df2,how='outer'))
# print()
# print(df2.join(df1))

'''Grouping '''
# data = {
#     'Category': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'B'],
#     'Store': ['S1', 'S1', 'S2', 'S2', 'S1', 'S2', 'S2', 'S1'],
#     'Sales': [100, 200, 150, 250, 120, 180, 200, 300],
#     'Quantity': [10, 15, 12, 18, 8, 20, 15, 25],
#     'Date': pd.date_range('2023-01-01', periods=8)
# }
# df = pd.DataFrame(data)
# print(df)
# dog=df.groupby('Category')['Sales'].sum()
# print()
# print(dog)
# cat=df.groupby('Store')['Sales'].sum()
# print(cat)
#multiple column 
# f=df.groupby(['Category','Store'])['Sales'].sum()
# print(f)

'''aggregation'''
# print(df['Sales'].mean())
# print(df['Sales'].median())
# print(df['Sales'].agg(['sum','mean','min','max','std','median']))


'''Pivot Tables'''
# data = {
#     'Date': pd.date_range('2023-01-01', periods=20),
#     'Product': ['A', 'B', 'C', 'D'] * 5,
#     'Region': ['East', 'West', 'North', 'South', 'East', 'West', 'North', 'South', 'East', 'West',
#                'North', 'South', 'East', 'West', 'North', 'South', 'East', 'West', 'North', 'South'],
#     'Sales': np.random.randint(100, 1000, 20),
#     'Units': np.random.randint(10, 100, 20),
#     'Rep': ['John', 'Mary', 'Bob', 'Alice', 'John', 'Mary', 'Bob', 'Alice', 'John', 'Mary',
#             'Bob', 'Alice', 'John', 'Mary', 'Bob', 'Alice', 'John', 'Mary', 'Bob', 'Alice']
# }

# df = pd.DataFrame(data)

# df['Month'] = df['Date'].dt.month_name()
# df['Quarter'] = 'Q' + df['Date'].dt.quarter.astype(str)
# print(df)
# pivot1=pd.pivot_table(df,values='Sales',index='Region',columns='Product',aggfunc='std')
# pivot2=pd.pivot_table(df,values=['Sales','Units'],index='Region',columns='Product',aggfunc='mean')
# print(pivot2)

# print(pd.crosstab(df['Region'],df['Product']))  # for counting purpose 




'''Basic Operation '''
df1 = pd.DataFrame({
    'A': [1, 2, 3, 4, 5],
    'B': [10, 20, 30, 40, 50],
    'C': [100, 200, 300, 400, 500]
})
print(df1.shape)
print()
print(df1.columns)
print()
print(df1.describe())
print()
print(df1['A'] + 10)
print()
def square(x):
    return x**2
print()
df1['D'] = df1["B"].apply(lambda x : x**2)
# df1['B'] = df1["B"].apply(lambda x : x**2)
print()
# df1['D'] = df1["B"].apply(square)
print(df1)


