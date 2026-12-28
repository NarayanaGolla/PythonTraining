import pandas as pd
import numpy as np
from numpy.random import randn
np.random.seed(101)

def generateRand():
    print(print(np.random.rand(3)))

def DataFrameexample():
      df = pd.DataFrame(randn(5, 4), ['A', 'B', 'C', 'D', 'E'], ['W', 'X', 'Y', 'Z'])
      print(df['W'])
      print(df.W)
      print(df[['W', 'Z']])
      df['new'] = df['W'] + df['Y']
      print(df)

      """
                  W         X         Y         z
        A  2.706850  0.628133  0.907969  0.503826
        B  0.651118 -0.319318 -0.848077  0.605965
        C -2.018168  0.740122  0.528813 -0.589001
        D  0.188695 -0.758872 -0.933237  0.955057
        E  0.190794  1.978757  2.605967  0.683509
    
        """

def DataFrameDrop():
    df = pd.DataFrame(randn(5, 4), ['A', 'B', 'C', 'D', 'E'], ['W', 'X', 'Y', 'Z'])
    df['new'] = df['W'] + df['Y']
    print(df)
    #print(df.drop('new', axis=1))
    df.drop('new', axis=1, inplace=True)
    print(df)

    print(df.drop('E', axis=0))
    print(df.shape)



    """
              W         X         Y         Z       new
A  2.706850  0.628133  0.907969  0.503826  3.614819
B  0.651118 -0.319318 -0.848077  0.605965 -0.196959
C -2.018168  0.740122  0.528813 -0.589001 -1.489355
D  0.188695 -0.758872 -0.933237  0.955057 -0.744542
E  0.190794  1.978757  2.605967  0.683509  2.796762
          W         X         Y         Z
A  2.706850  0.628133  0.907969  0.503826
B  0.651118 -0.319318 -0.848077  0.605965
C -2.018168  0.740122  0.528813 -0.589001
D  0.188695 -0.758872 -0.933237  0.955057
E  0.190794  1.978757  2.605967  0.683509
          W         X         Y         Z       new
A  2.706850  0.628133  0.907969  0.503826  3.614819
B  0.651118 -0.319318 -0.848077  0.605965 -0.196959
C -2.018168  0.740122  0.528813 -0.589001 -1.489355
D  0.188695 -0.758872 -0.933237  0.955057 -0.744542
E  0.190794  1.978757  2.605967  0.683509  2.796762
    
    """
def DataFrameloc():
    df = pd.DataFrame(randn(5, 4), ['A', 'B', 'C', 'D', 'E'], ['W', 'X', 'Y', 'Z'])
    print(df.loc['A'])
    print(df.iloc[2])
    print(df.loc['B', 'Y'])
    print(df.loc[['A', 'B'], ['W', 'Y']])

    """
    W    2.706850
X    0.628133
Y    0.907969
Z    0.503826
    """

DataFrameloc()