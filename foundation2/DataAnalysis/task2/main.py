import numpy as np
import matplotlib.pyplot as plt

def logistic(x, L=1, k=1, x0=0):
    return L/(1+np.exp(-k*(x-x0)))

x = np.linspace(-10, 10, 200)

plt.figure(figsize=(12, 8))

# 基础版
plt.subplot(2, 2, 1)
plt.plot(x, logistic(x))
plt.title("Logistic Function")

# 改变 L
plt.subplot(2, 2, 2)
plt.plot(x, logistic(x, L=1), label="L=1")
plt.plot(x, logistic(x, L=2), label="L=2")
plt.plot(x, logistic(x, L=3), label="L=3")
plt.title("Effect of L")
plt.legend()

# 改变 k
plt.subplot(2, 2, 3)
plt.plot(x, logistic(x, k=0.5), label="k=0.5")
plt.plot(x, logistic(x, k=1), label="k=1")
plt.plot(x, logistic(x, k=2), label="k=2")
plt.title("Effect of k")
plt.legend()

# 改变 x0
plt.subplot(2, 2, 4)
plt.plot(x, logistic(x, x0=-3), label="x0=-3")
plt.plot(x, logistic(x, x0=0), label="x0=0")
plt.plot(x, logistic(x, x0=3), label="x0=3")
plt.title("Effect of x0")
plt.legend()

plt.tight_layout()
plt.show()