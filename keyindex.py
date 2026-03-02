import pandas as pd 
calories = {"day1":420, "day2": 380, "day 3":390}
myvar= pd.Series(calories,index=["day1","day=2"])
print(myvar)