import pandas as pd
import numpy as np
from numpy.random import randn

data = {'Company':['GOOG','GOOG','MSFT','MSFT','FB','FB'],
        'Person':['Sam','Charlie','Amy','Vanessa','Carl','Sarah'],
        'Sales':[200,120,340,124,243,350]
        }

df=pd.DataFrame(data)
#print(df)
"""
  Company   Person  Sales
0    GOOG      Sam    200
1    GOOG  Charlie    120
2    MSFT      Amy    340
3    MSFT  Vanessa    124
4      FB     Carl    243
5      FB    Sarah    350
"""

byCompa=df.groupby('Company')
#print(byCompany) #<pandas.core.groupby.generic.DataFrameGroupBy object at 0x000002B7ADF8C530>

# Aggregations on numeric columns only
mean_sales = byCompa['Sales'].mean()  # Calculate mean Sales
sum_sales = byCompa['Sales'].sum()    # Calculate sum of Sales
"""
Company
FB      593
GOOG    320
MSFT    464
Name: Sales, dtype: int64

"""
std_sales = byCompa['Sales'].std()    # Calculate sum of Sales
#print(sum_sales)

fb_sales = byCompa['Sales'].sum().loc['FB']
#print(fb_sales)

"""
 593
"""

count = df.groupby('Company').count()
#print(count)

"""
  Company   Person  Sales
0    GOOG      Sam    200
1    GOOG  Charlie    120
2    MSFT      Amy    340
3    MSFT  Vanessa    124
4      FB     Carl    243
5      FB    Sarah    350



         Person  Sales
Company               
FB            2      2
GOOG          2      2
MSFT          2      2

"""
describe = df.groupby('Company').describe()
#print(describe)
"""
  Company   Person  Sales
0    GOOG      Sam    200
1    GOOG  Charlie    120
2    MSFT      Amy    340
3    MSFT  Vanessa    124
4      FB     Carl    243
5      FB    Sarah    350

        Sales                                                        
        count   mean         std    min     25%    50%     75%    max
Company                                                              
FB        2.0  296.5   75.660426  243.0  269.75  296.5  323.25  350.0
GOOG      2.0  160.0   56.568542  120.0  140.00  160.0  180.00  200.0
MSFT      2.0  232.0  152.735065  124.0  178.00  232.0  286.00  340.0

"""
transpose = df.groupby('Company').describe().transpose()
#print(transpose)
"""
  Company   Person  Sales
0    GOOG      Sam    200
1    GOOG  Charlie    120
2    MSFT      Amy    340
3    MSFT  Vanessa    124
4      FB     Carl    243
5      FB    Sarah    350

Company              FB        GOOG        MSFT
Sales count    2.000000    2.000000    2.000000
      mean   296.500000  160.000000  232.000000
      std     75.660426   56.568542  152.735065
      min    243.000000  120.000000  124.000000
      25%    269.750000  140.000000  178.000000
      50%    296.500000  160.000000  232.000000
      75%    323.250000  180.000000  286.000000
      max    350.000000  200.000000  340.000000


"""

fbtranspose = df.groupby('Company').describe().transpose()['FB']
print(fbtranspose)

"""

Sales  count      2.000000
       mean     296.500000
       std       75.660426
       min      243.000000
       25%      269.750000
       50%      296.500000
       75%      323.250000
       max      350.000000
Name: FB, dtype: float64

"""