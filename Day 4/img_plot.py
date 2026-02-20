import matplotlib.pyplot as plt
import matplotlib.image as mpimg

img = plt.imread("OIB.jpg")   # image must be in same folder
plt.imshow(img)
plt.axis("off")
plt.show()

