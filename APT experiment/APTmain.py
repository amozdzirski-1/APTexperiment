import numpy as np
import matplotlib.pyplot as plt

data = np.genfromtxt("APTdata.txt", dtype = "float", delimiter=",", skip_header=1)
y = data[:,0]
mass_blue_tac = data[:,1]
x = data[:,2]
massUncert = data[:,3]
heightUncert = data[:,4]
l0 = 2.6
l1 = 0.2

"""
plt.errorbar(x, y, yerr = heightUncert, fmt = "rx")
plt.xlabel("Mass of APT / g")
plt.ylabel("Height reached / cm")
plt.grid()
plt.savefig("plot", dpi=600)
"""

## making least squares fit
m = (np.mean((1/x) * y) - np.mean(1/x) * np.mean(y)) / (np.mean((1/x)**2) - (np.mean(1/x))**2)
c = (np.mean(y) * np.mean((1/x)**2) - np.mean((1/x) * y)*np.mean(1/x))  / (np.mean(1/x**2) - (np.mean(1/x))**2)
sigmaG = np.sqrt(np.abs(1/5 * 1/(np.mean((1/x)**2) - (np.mean(1/x))**2) * 2**2))
sigmaC = np.sqrt(np.abs(1/5 * (np.mean((1/x**2))/(np.mean((1/x)**2) - np.mean(1/x)**2) * 2**2)))
chiSqu = np.sum((m*1/x + c - y)**2/(2)**2)
print("slope = ", m, "+/-", sigmaG)
print("intercept = ", c, "+/-", sigmaC)
print("Chi-Square = ", chiSqu)

k = (2*981)/(l0-l1)**2 * m
print("k = ", k, "g/s^-2")



plt.plot(1/x, m*1/x + c)
plt.errorbar(1/x, y, yerr = heightUncert, fmt = 'bx')
plt.xlabel("1/Mass of APT / g^-1")
plt.ylabel("Height reached / cm")
plt.grid()
plt.show()
#plt.savefig("plot_inverse", dpi=600)

