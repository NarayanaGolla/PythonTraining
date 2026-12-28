import pandas as pd
import numpy as np
from numpy.random import randn


def pandantuple():
    outside = ['G1', 'G1', 'G1', 'G2', 'G2', 'G2']
    inside = [1, 2, 3, 1, 2, 3]
    hier_index = list(zip(outside, inside))
    print(hier_index) # [('G1', 1), ('G1', 2), ('G1', 3), ('G2', 1), ('G2', 2), ('G2', 3)]
    hier_index12 = pd.MultiIndex.from_tuples(hier_index)
    print(hier_index12)

    """
    MultiIndex([('G1', 1),
            ('G1', 2),
            ('G1', 3),
            ('G2', 1),
            ('G2', 2),
            ('G2', 3)],
           )
    
    """

    df = pd.DataFrame(randn(6, 2), hier_index12, ['A', 'B'])
    print(df)

    """
                    A         B
(G1, 1) -1.093517 -0.438691
(G1, 2) -1.253921 -0.068027
(G1, 3) -0.094640 -0.461231
(G2, 1)  2.510710  0.010930
(G2, 2) -0.500481  0.400223
(G2, 3)  0.759136 -0.968931

             A         B
G1 1  1.386188  1.356770
   2 -0.266641  0.875233
   3 -0.401921 -1.455001
G2 1  0.182975 -1.482763
   2  0.345471 -0.574291
   3 -0.676408 -1.101347

    """
    print(df.loc['G1'])
    print(df.loc['G1'].loc[1])
    df.index.names = ['Groups', 'Num']
    print(df.loc['G2'].loc[2]['B'])

    print(df.xs('G1'))
    print(df.xs(1, level='Num'))

pandantuple()
