import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,30,40]
plt.subplot(1,2,2)
plt.plot(x,y)
plt.show()
import matplotlib.pyplot as plt

plt.subplot(1, 2, 1)
plt.plot([1, 2, 3], [10, 20, 30])
plt.title("Plot 1")

plt.subplot(1, 2, 2)
plt.plot([1, 2, 3], [30, 20, 10])
plt.title("Plot 2")

plt.show()