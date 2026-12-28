import pandas as pd
import numpy as np
from numpy.random import randn

outside=['G1','G1','G1','G2','G2','G2']
inside=[1,2,3,1,2,3]
hier_index= list(zip(outside , inside))
#print(hier_index)

"""
[('G1', 1), ('G1', 2), ('G1', 3), ('G2', 1), ('G2', 2), ('G2', 3)]
"""

hier_index= pd.MultiIndex.from_tuples(hier_index)
#print(hier_index)

"""
MultiIndex([('G1', 1),
            ('G1', 2),
            ('G1', 3),
            ('G2', 1),
            ('G2', 2),
            ('G2', 3)],
           )

"""

df = pd.DataFrame(randn(6,2) , hier_index , ['A','B'])
#print(df)

"""
df = pd.DataFrame(randn(6,2))

          0         1
0  0.931186  0.181640+
1 -0.363771  0.556572
2  0.463079  1.431934
3 -0.270824 -0.604818
4  1.481562  0.905086
5 -1.062810 -0.526113

df = pd.DataFrame(randn(6,2) , hier_index )
             0         1
G1 1 -0.495156  0.957863
   2  0.501209  0.315787
   3  0.675848  0.090727
G2 1  1.161147 -1.084094
   2 -1.676106  0.776308
   3  0.405372  0.874339
   
                A         B
G1 1 -0.753351  0.620512
   2 -0.305881  1.076605
   3  0.617338  0.978249
G2 1 -0.487211  0.256248
   2  0.849783  0.621699
   3 -0.175633  2.812884

"""

#print(df.loc['G1'])

"""
          A         B
1  0.234092 -0.011801
2  0.865182 -0.310794
3  0.023064  1.636900

"""

#print(df.loc['G1'].loc[1])

"""
A    0.383962
B    0.248743
"""
df.index.names = ['Groups' , 'Num']
#print(df)

"""
                   A         B
Groups Num                    
G1     1   -0.922833 -1.257007
       2    1.351856 -0.240800
       3   -1.592708  0.060817
G2     1   -0.522728 -1.597547
       2    0.341646 -0.348052
       3    2.006485 -2.470554
"""

#print(df.loc['G2'].loc[2]['B'])

"""
0.713098614818456
"""

#print(df.xs('G1'))

"""
            A         B
Num                    
1   -1.369061  1.517830
2    0.695508  0.778219
3    0.543322 -0.387467

"""

print(df.xs(1 , level='Num'))

"""

               A         B
Groups                    
G1      1.743695  0.293689
G2      0.891706  0.915936

"""