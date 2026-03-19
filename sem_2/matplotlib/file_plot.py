import matplotlib.pyplot as plt 
x,y=[],[] 
for row in open('test.txt','r'): 
    a,b=[int(k) for k in row.split()] 
    x.append(a) 
    y.append(b) 
plt.plot(x,y) 
plt.show() 