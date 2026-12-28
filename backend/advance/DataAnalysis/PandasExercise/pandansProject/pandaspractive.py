import pandas as pd
import numpy as np

labels=['a','b','c']
my_data=[10,20,30]
d={'a':10 , 'b':20,'c':30}
arr=np.array(my_data)
#print(pd.Series(my_data))
#print(pd.Series(data=my_data))
#print(pd.Series(arr))

###################################

print(pd.Series(data=my_data , index=labels))
#print(pd.Series(my_data ,labels))
#print(pd.Series(d))


#################################














