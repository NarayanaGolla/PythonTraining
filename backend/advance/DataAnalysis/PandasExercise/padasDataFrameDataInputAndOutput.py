import pandas as pd
import numpy as np
from numpy.random import randn
from lxml import etree

from sqlalchemy import create_engine

# Example XML data
xml_data = "<root><child>Hello, lxml!</child></root>"

# Parse the XML
root = etree.fromstring(xml_data)

# Print the child element's text
#print(root[0].text)  # Output: Hello, lxml!

# Reading the CSV file
df = pd.read_csv('example.csv')

# Display the first few rows
#print(df.head())

"""

      Name  Age Department  Salary
0    Alice   30         HR   50000
1      Bob   25         IT   60000
2  Charlie   35    Finance   70000
3    Diana   28  Marketing   55000

"""

#print("********Head end ***************")

df.to_csv('output.csv')
#df = pd.read_csv('output.csv')
#print(pd.read_csv('output.csv'))

"""
   Unnamed: 0     Name  Age Department  Salary
0           0    Alice   30         HR   50000
1           1      Bob   25         IT   60000
2           2  Charlie   35    Finance   70000
3           3    Diana   28  Marketing   55000
"""

#print("************index=False start***********")

df.to_csv('output.csv' , index=False)
#df = pd.read_csv('output.csv')
#print(pd.read_csv('output.csv'))

"""
      Name  Age Department  Salary
0    Alice   30         HR   50000
1      Bob   25         IT   60000
2  Charlie   35    Finance   70000
3    Diana   28  Marketing   55000

"""
#print(pd.read_excel('sample.xlsx' , sheet_name='Sheet1'))

"""
      Name  Age Department  Salary
0    Alice   30         HR   50000
1      Bob   25         IT   60000
2  Charlie   35    Finance   70000
3    Diana   28  Marketing   55000

"""

#df.to_excel('sample.xlsx' , sheet_name='Sheet2')

data = pd.read_html('login.html')

# Access the first table (as there might be multiple tables)
df = data[0]

# Display the DataFrame
print(df)

# Example: Connecting to a SQLite database
engine = create_engine('sqlite:///example.db')
engine = create_engine('sqlite:///:memory:')

# Example: Connecting to a PostgreSQL database
# engine = create_engine('postgresql://username:password@localhost:5432/mydatabase')

# Example: Connecting to a MySQL database
# engine = create_engine('mysql+pymysql://username:password@localhost:3306/mydatabase')

from sqlalchemy import create_engine, text
with engine.connect() as conn:
    result = conn.execute(text("SELECT VERSION()"))
    for row in result:
        print(row[0])