# bounce.py
#
# Exercise 1.5

height = 100
hits =10
bounceCount =0
while bounceCount <hits:
    
    height  = height *(3/5)
    bounceCount = bounceCount +1
    print (bounceCount,round(height,4))

