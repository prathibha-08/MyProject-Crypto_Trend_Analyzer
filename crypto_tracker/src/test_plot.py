import matplotlib
import matplotlib.pyplot as plt

# Force GUI backend
matplotlib.use('TkAgg')

# Simple test chart
plt.plot([1, 2, 3, 4], [10, 20, 25, 30], marker='o')
plt.title("Matplotlib Test")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.savefig("data/test_chart.png")
print("✅ Chart saved as data/test_chart.png")

plt.show(block=True)
