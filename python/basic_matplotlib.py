import matplotlib.pyplot as plt

categories = ['Bread', 'oreo', 'Eggs','curd','kinderjoy','ghee']
categories2 = ['Milk','kinderjoy','Eggs','ghee','oreo','jim jam']
sales = [150, 200, 120,230,120,250]
sales2 = [220,120,230,180,230,120]
plt.bar(categories, sales, linestyle = '--',color = 'g', label ='Dairy')
plt.bar(categories2, sales2, linestyle = '-.',color ='m', label = "choco")
plt.xlabel('Products')
plt.ylabel('Sales')
plt.title('Product Sales Overview')
plt.legend()
plt.show()