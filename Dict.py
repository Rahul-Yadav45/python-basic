
# data = {'rk':88,'pk':90,'sp': 98}

# print(data['pk'])

# data.get() dictionary se data fetch karta hai.

# print(data.get('dk'))

# add two value in a dic
# data mix karne ke liye (dict(zip(key,valus)))

key = {'sd','ap','mf','tk'}
valus = {12,34,55,7,}

data = (dict(zip(key,valus)))
print(data)
print(data.get('sd'))
#data pop karne ke liye

data.pop('ap')
print(data)



data = {'js': 'vscode','java': ['vscode','ijj','eclips'], 'python':{'vscode','pycharm'}}
print(data)

print(data['java'][2])
print(list(data))

