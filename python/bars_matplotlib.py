import matplotlib.pyplot as plt
import numpy as np
x = np.arange(1,6)
categories1 = [1,3,6,7,9]
categories2 = [1,4,3,7,8]
width = 0.45
plt.bar(x - width/2,categories1, width=width, color = 'g', label ='Dairy')
plt.bar(x + width/2,categories2, width=width, color ='m', label = "choco")
plt.xlabel('Products')
plt.ylabel('Sales')
plt.title('Product Sales Overview')
plt.legend()
plt.show()