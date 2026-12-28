import pandas as pd
import numpy as np
from numpy.random import randn
data = { "col1" : [1,2,3,4,7,9],
         "col2" : [444 ,555,666,444,888,999],
         "col3" : ["abc" , "def" , "ghi" , "xyz","abc","rty"]
}

df = pd.DataFrame(data)
#print(df)

"""
   col1  col2 col3
0     1   444  abc
1     2   555  def
2     3   666  ghi
3     4   444  xyz

"""
#print(df.head())

"""
   col1  col2 col3
0     1   444  abc
1     2   555  def
2     3   666  ghi
3     4   444  xyz

   col1  col2 col3
0     1   444  abc
1     2   555  def
2     3   666  ghi
3     4   444  xyz
4     7   888  abc

"""

#print(df['col2'].unique()) #[444 555 666 888 999]

#print(len(df['col2'].unique()))

#print(df['col2'].nunique())

#print(df['col2'].value_counts())

"""
col2
444    2
555    1
666    1
888    1
999    1
"""

def times2(x):
    return x*2

#print(df['col2'].apply(times2))

"""

0     888
1    1110
2    1332
3     888
4    1776
5    1998

"""

#print(df['col2'].apply(lambda x: x*2))

"""
0     888
1    1110
2    1332
3     888
4    1776
5    1998
"""

#print(df.drop('col1' , axis=1))

"""
   col2 col3
0   444  abc
1   555  def
2   666  ghi
3   444  xyz
4   888  abc
5   999  rty
"""

#print(df.columns)
"""
Index(['col1', 'col2', 'col3'], dtype='object')
"""

#print(df.sort_values('col2'))

#print(df.sort_values(by='col2'))

#print(df.isnull)

#print(df)

"""
   col1  col2 col3
0     1   444  abc
1     2   555  def
2     3   666  ghi
3     4   444  xyz
4     7   888  abc
5     9   999  rty

"""

data = {
    'A':['foo','foo','foo','bar','bar','bar'],
    'B':['one' , 'one' , 'two' , 'two' , 'one' , 'one'],
    'C':['x','y','x','y','x','y'],
    'D':[1,3,2,5,4,1],
}

df12=pd.DataFrame(data)
#print(df)

"""
     A    B  C  D
0  foo  one  x  1
1  foo  one  y  3
2  foo  two  x  2
3  bar  two  y  5
4  bar  one  x  4
5  bar  one  y  1


"""

df_pivot = df12.pivot_table(values='D' , index=['A' , 'B'] , columns='C')
print(df_pivot)

"""
C          x    y
A   B            
bar one  4.0  1.0
    two  NaN  5.0
foo one  1.0  3.0
    two  2.0  NaN


"""