import pandas as pd
import numpy as np
from numpy.random import randn

df = pd.DataFrame(randn(5,4) , ['A','B','C','D','E'] , ['W' , 'X' , 'Y' , 'Z'])
def pandasconditon():
    print(df)
    print(df >0)
    """
A   True  False  False  False
B   True   True  False   True
C  False   True  False   True
D   True  False   True   True
E  False   True  False  False

    """

print(df[df >0])

"""
          W         X         Y         Z
A  1.878196  0.563335       NaN       NaN
B       NaN  0.316143  0.117283  0.413085
C       NaN  1.062666  0.152472       NaN
D       NaN       NaN  0.155023       NaN
E       NaN  0.332516  1.843798       NaN
"""

def pandasconditonwithread():
    print(df[df['W'] > 0]['X'])
    print(df[df['Z'] > 0][['X','Y']] )

def pandasconditonWithAndOrOperator():
    print(df[(df['Z'] > 0) & (df['Y'] > 0)])
    print(df[(df['Z'] > 0) | (df['Y'] > 0)])

def pandasAddNewColumn():
    newind = ['CA', 'NY', 'WY', 'OR', 'CO']
    df['States'] = newind
    # print(df)
    df.set_index('States')
    df.reset_index()


pandasconditon()