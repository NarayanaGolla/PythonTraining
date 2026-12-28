import pandas as pd
import numpy as np
from numpy.random import randn

data = {'A':['A0','A1','A2','A3'],
        'B':['B0','B1','B2','B3'],
        'C':['C0','C1','C2','C3'],
        'D':['D0','D1','D2','D3']
        }

#print(pd.DataFrame(data , index=[0,1,2,3]))

df1 = pd.DataFrame(data , index=[0,1,2,3])

"""
    A   B   C   D
0  A0  B0  C0  D0
1  A1  B1  C1  D1
2  A2  B2  C2  D2
3  A3  B3  C3  D3

"""

data = {'A':['A4','A5','A6','A7'],
        'B':['B4','B5','B6','B7'],
        'C':['C4','C5','C6','C7'],
        'D':['D4','D5','D6','D7']
        }
df2 = pd.DataFrame(data , index=[4,5,6,7])
#print(df2)
"""
    A   B   C   D
4  A4  B4  C4  D4
5  A5  B5  C5  D5
6  A6  B6  C6  D6
7  A7  B7  C7  D7

"""

data = {'A':['A8','A9','A10','A11'],
        'B':['B8','B9','B10','B11'],
        'C':['C8','C9','C10','C11'],
        'D':['D8','D9','D10','D11']
        }
df3 = pd.DataFrame(data , index=[8,9,10,11])
#print(df3)

"""
      A    B    C    D
8    A8   B8   C8   D8
9    A9   B9   C9   D9
10  A10  B10  C10  D10
11  A11  B11  C11  D11


"""

concat=pd.concat([df1 , df2 , df3])
#print(concat)

"""

      A    B    C    D
0    A0   B0   C0   D0
1    A1   B1   C1   D1
2    A2   B2   C2   D2
3    A3   B3   C3   D3
4    A4   B4   C4   D4
5    A5   B5   C5   D5
6    A6   B6   C6   D6
7    A7   B7   C7   D7
8    A8   B8   C8   D8
9    A9   B9   C9   D9
10  A10  B10  C10  D10
11  A11  B11  C11  D11

"""

concatcol=pd.concat([df1 , df2 , df3],axis=1)
#print(concatcol)

"""
      A    B    C    D    A    B    C    D    A    B    C    D
0    A0   B0   C0   D0  NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN
1    A1   B1   C1   D1  NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN
2    A2   B2   C2   D2  NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN
3    A3   B3   C3   D3  NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN
4   NaN  NaN  NaN  NaN   A4   B4   C4   D4  NaN  NaN  NaN  NaN
5   NaN  NaN  NaN  NaN   A5   B5   C5   D5  NaN  NaN  NaN  NaN
6   NaN  NaN  NaN  NaN   A6   B6   C6   D6  NaN  NaN  NaN  NaN
7   NaN  NaN  NaN  NaN   A7   B7   C7   D7  NaN  NaN  NaN  NaN
8   NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN   A8   B8   C8   D8
9   NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN   A9   B9   C9   D9
10  NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN  A10  B10  C10  D10
11  NaN  NaN  NaN  NaN  NaN  NaN  NaN  NaN  A11  B11  C11  D11

"""

left = {'key':['K0','K1','K2','K3'],
        'A':['A0','A1','A2','A3'],
        'B':['B0','B1','B2','B3']
        }

left_pd = pd.DataFrame(left)
#print(left)

"""
  key   A   B
0  K0  A0  B0
1  K1  A1  B1
2  K2  A2  B2
3  K3  A3  B3
"""

right = {'key':['K0','K1','K2','K3'],
        'C':['C0','C1','C2','C3'],
        'D':['D0','D1','D2','D3']
        }

#print(pd.DataFrame(right))
right_pd = pd.DataFrame(right)

"""
  key   A   B
0  K0  A0  B0
1  K1  A1  B1
2  K2  A2  B2
3  K3  A3  B3


  key   C   D
0  K0  C0  D0
1  K1  C1  D1
2  K2  C2  D2
3  K3  C3  D3
"""


inner_merge = pd.merge(left_pd , right_pd , how='inner' , on='key')
#print(inner_merge)

"""
  key   A   B   C   D
0  K0  A0  B0  C0  D0
1  K1  A1  B1  C1  D1
2  K2  A2  B2  C2  D2
3  K3  A3  B3  C3  D3
"""


left = {'key1':['K0','K0','K1','K2'],
        'key2':['K0','K1','K0','K1'],
        'A':['A0','A1','A2','A3'],
        'B':['B0','B1','B2','B3']
        }

right = {'key1':['K0','K1','K2','K3'],
         'key2': ['K0', 'K0', 'K0', 'K0'],
        'C':['C0','C1','C2','C3'],
        'D':['D0','D1','D2','D3']
        }

left_pd1 = pd.DataFrame(left)
right_pd1 = pd.DataFrame(right)

#right and left
outer_merge = pd.merge(left_pd1 , right_pd1 , how='outer' , on=['key1','key2'])
#print(outer_merge)

"""
  key1 key2    A    B    C    D
0   K0   K0   A0   B0   C0   D0
1   K0   K1   A1   B1  NaN  NaN
2   K1   K0   A2   B2   C1   D1
3   K2   K0  NaN  NaN   C2   D2
4   K2   K1   A3   B3  NaN  NaN
5   K3   K0  NaN  NaN   C3   D3



"""

left = {
        'A':['A0','A1','A2'],
        'B':['B0','B1','B2']
        }

left=pd.DataFrame(left , index=['K0' , 'K1' , 'K2'])
#print(left)
"""
     A   B
K0  A0  B0
K1  A1  B1
K2  A2  B2
"""

right = {
        'C':['C0','C1','C2'],
        'D':['D0','D1','D2']
        }

right=pd.DataFrame(right , index=['K0' , 'K1' , 'K2'])
#print(right)

"""
     C   D
K0  C0  D0
K1  C1  D1
K2  C2  D2
"""

leftjoin=left.join(right , how='outer')
print(leftjoin)

"""
     A   B   C   D
K0  A0  B0  C0  D0
K1  A1  B1  C1  D1
K2  A2  B2  C2  D2

"""