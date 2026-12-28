import pandas as pd
import numpy as np

labels=['a','b','c']
my_data=[10,20,30]
d={'a':10 , 'b':20,'c':30}
arr=np.array(my_data)
#print(pd.Series(my_data))
#print(pd.Series(data=my_data))
#print(pd.Series(arr))
"""
0    10
1    20
2    30
"""

#print(pd.Series(data=my_data , index=labels))
#print(pd.Series(my_data ,labels))
#print(pd.Series(d))
"""
a    10
b    20
c    30
"""

#print(pd.Series([1,2,3,4] , ["USA","Germany","USA","JAPAN"]))

"""
USA        1
Germany    2
USA        3
JAPAN      4
"""

ser1 = pd.Series([1,2,3,4] , ["USA","Germany","USSR","JAPAN"])
#print(ser1['USA']) # 1

#print(pd.Series(data=labels))
"""
0    a
1    b
2    c

"""

ser3=pd.Series(data=labels)
#print(ser3[0]) #a

ser1 = pd.Series([1,2,3,4] , ["USA","Germany","USSR","JAPAN"])
ser2 = pd.Series([1,2,5,4] , ["USA","Germany","ITALY","JAPAN"])

print(ser1 + ser2)

"""
Germany    4.0
ITALY      NaN
JAPAN      8.0
USA        2.0
USSR       NaN
"""