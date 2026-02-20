import pandas as pd
data={
    'name':['arun','varun','kumar','bob'],
    'age':[43,22,32,20],
    'salary':[70000,25000,50000,20000]
}
result=pd.DataFrame(data)
result.index = range(1, len(result) + 1)

print(result)