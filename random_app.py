

import random

# ver 1
res = {'burger':0, 'sandwich':0, 'soup':0}
for n in range(100):
    c = (random.choice(list(res.keys())))
    res[c]+=1
print(res)


# ver 2
lunch = ['burger', 'sandwich', 'soup']
res = {item: 0 for item in lunch}
for n in range(100):
    c = (random.choice(lunch))
    res[c]+=1
print(res)




# random 100次
# 秀出結果
# 最高的選項