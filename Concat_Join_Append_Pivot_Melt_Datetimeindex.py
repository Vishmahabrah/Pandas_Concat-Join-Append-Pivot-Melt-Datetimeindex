#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np


# In[2]:


df1=pd.DataFrame({'A':[1,2,3],'B':[40,50,60]},index = ['A','B','C'])
df2=pd.DataFrame({'C':[4,5,6],'D':[40,50,60]},index=['A','B','C'])
print(df1)
print(df2)


# In[3]:


df1.join(df2) # index data must be same otherwise not working


# In[4]:


rk=df2.join(df1,how='right') # same as work inner method
print(rk)


# In[5]:


lk=df1.join(df2,how='left')# same as work outer method
print(lk)


# In[6]:


df1=pd.DataFrame({'A':[1,2,3],'B':[40,50,60]},index = ['A','B','C'])
df2=pd.DataFrame({'A':[4,5,6],'B':[40,50,60]},index=['A','B','C'])
print(df1)
print(df2)


# In[7]:


df1.join(df2,lsuffix='pri') # (lsuffix= left )when col name are same then use this funtion for differentiate


# In[8]:


df1.join(df2,rsuffix='pari')# (rsuffix= rigt) when col name are same then use this funtion for differentiate


# **PANDAS APPEND FUNCTION**

# In[59]:


import pandas as pd
import numpy as np


# In[60]:


df1=pd.DataFrame({'A':[1,2,3],'B':[40,50,60]})
df2=pd.DataFrame({'C':[4,5,6],'D':[10,20,30]})
print(df1)
print ( df2)


# In[61]:


df3 = pd.concat([df1, df2], ignore_index=True) # append  Function concat function same
#df3=df1.append(df2,ignore_index=True)
print(df3)


# **PANDAS PIVOT TABLE**

# In[62]:


import numpy as np
import pandas as pd


# In[70]:


sd=pd.read_csv("/Users/pritamsaha/Downloads/food.csv")
print(sd)


# In[81]:


kp=sd.pivot_table(index='Name', columns = 'Year', aggfunc='count')  #Agg func use what does perfom like sum, mean,median,min,max etc
print(kp)


# In[84]:


kp = sd.pivot_table(index='Name', columns='Year', aggfunc='count', fill_value='none')

#kp=sd.pivot_table(index='Name',columns='Year',fill_value='None')
print(kp)


# In[86]:


kp = sd.pivot_table(index='Name', columns='Year', aggfunc='count', fill_value=0,dropna=True) #thos col all data are NAN vale then this vol are totally removed
print(kp)


# **PANDAS MELT_FUNCTION**
# 

# In[87]:


import pandas as pd
import numpy as np


# In[106]:


df=pd.read_csv("/Users/pritamsaha/Downloads/food.csv")
print(df)


# In[109]:


pd.melt(df) # melt function are transformed or reshape data


# In[111]:


pd.melt(df, id_vars=['Name']) # those are knows identifier variables


# In[112]:


pd.melt(df,id_vars=['Name'],value_vars=['Loss'])# value_vars which col value are u went to see


# In[114]:


pd.melt(df,id_vars=['Name'],value_vars=['Loss'],var_name='Growth') # variable name ur choice


# In[117]:


pd.melt(df,id_vars=['Name'],value_vars=['Loss'],var_name='Growth',value_name='Profit') # value name change parameters


# **PANDAS DATETIMEINDEX FUNCTIONALITY**

# In[118]:


df1=pd.read_csv("/Users/pritamsaha/Downloads/food.csv")
print(df1)


# In[125]:


df1.dtypes


# In[127]:


type(df.Date[0])


# In[130]:


df1=pd.read_csv("/Users/pritamsaha/Downloads/food.csv",parse_dates=['Date'])#convert particular date/time col string to time stamp(date time col)
print(df1)


# In[129]:


df1.dtypes


# In[ ]:




