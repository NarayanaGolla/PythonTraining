import pandas as pd
import numpy as np
from numpy.random import randn

df = pd.DataFrame(randn(5,4) , ['A','B','C','D','E'] , ['W' , 'X' , 'Y' , 'Z'])
#print(df)

"""
          W         X         Y         Z
A -0.350846 -0.695342 -0.415532  0.506447
B  0.454598  0.447500  0.817572  2.621254
C  0.585380 -1.011875 -0.172952 -1.184561
D -0.111959  0.824030 -0.164521  0.278000
E  1.869358 -0.502736 -0.561066 -0.177147

"""

#print(df >0)

"""
       W      X      Y      Z
A  False   True  False   True
B  False   True   True  False
C   True  False   True  False
D  False   True   True  False
E  False  False  False  False
"""

booldf = df >0

#print(booldf)

"""
       W      X      Y      Z
A  False  False   True  False
B  False   True   True   True
C   True   True   True  False
D   True   True  False   True
E  False  False   True   True

"""

#print(df[booldf])

"""
          W         X         Y         Z
A       NaN  1.761044       NaN       NaN
B       NaN  0.108845  0.008005  0.178588
C       NaN       NaN       NaN       NaN
D  0.371585  1.641431  0.904699       NaN
E  0.571042  0.289548       NaN       NaN

"""

#print(df['W'] > 0)

"""
A     True
B     True
C    False
D    False
E    False

"""
#print(df)
#print(df[df['W'] > 0])

"""
          W         X         Y         Z
A  1.104394  0.199250  0.250068 -0.214093
B -0.415366  2.258772  0.061101 -0.427285
C -1.643719 -0.990448 -2.396438 -0.512541
D -0.848899 -0.120248  1.123068  0.549970
E -0.370118 -1.682539 -0.106996  1.127340
          W        X         Y         Z
A  1.104394  0.19925  0.250068 -0.214093

"""

#resultdf = df[df['Z'] > 0]
#print(resultdf)

"""
          W         X         Y         Z
A  0.037868  0.608524 -0.244173 -0.017730
C  0.994383 -0.477788  1.208762  0.154523
D  0.408695  0.490789 -0.055435  0.684506
E  1.006832 -0.407400  1.183573 -0.096651

"""

#resultdf = df[df['Z'] > 0]['X']
#resultdf = df[df['Z'] > 0][['X','Y']]  --
#print(resultdf)

# boolser = df['W'] > 0
# result = df[boolser]
# mycols = ['X' , 'Y']
# result[mycols]

#print(df[ (df['Z'] > 0) & (df['Y'] > 0) ])

#print(df[ (df['Z'] > 0) | (df['Y'] > 0) ])

#print(df)

"""
          W         X         Y         Z
A -0.284689 -1.884549 -0.238708  0.425642
B  0.151995  0.461750  0.883323  0.457317
C -0.226646  0.316416  0.053151  0.110493
D -0.012585 -0.702036  1.064127  1.178477
E  1.141024 -1.191381  0.014826  1.968888


"""

#print(df.reset_index())

"""
  index         W         X         Y         Z
0     A -0.145086 -0.034389 -1.201234  0.477179
1     B  0.091411  0.085141 -1.566724  0.428450
2     C -0.791953  0.633021  1.544451  0.423351
3     D  0.478679  0.511267  0.678238 -0.360321
4     E  0.280666  0.377093 -0.418028  0.912190

"""
newind = ['CA' , 'NY' , 'WY' , 'OR' , 'CO']
df['States'] = newind
#print(df)

"""
          W         X         Y         Z States
A  0.033969 -0.642436 -0.742057 -0.943314     CA
B -0.053820  0.304904 -0.369588  0.742016     NY
C -1.394439 -0.556219  0.852168  0.752751     WY
D -1.947390 -1.169661  1.318619 -0.779623     OR
E -0.333689  0.439585 -1.151707  2.435384     CO


"""

#df.set_index('States')
print(df)