import numpy as np
import matplotlib.pyplot as plt

data = np.genfromtxt("APT_varying_mass_data.txt", dtype = "float", delimiter=",", skip_header=1)
y = data[:,0]
mass_blue_tac = data[:,1]
x = data[:,2]
massUncert = data[:,3]
heightUncert = data[:,4]
h_uncert = 0.24
l0 = 2.6
l1 = 0.2


'''''
plt.errorbar(x, y, yerr = heightUncert, fmt = "rx")
plt.xlabel("Mass of APT / g")
plt.ylabel("Height reached / cm")
plt.grid()
plt.savefig("plot", dpi=600)
'''


## making least squares fit
m = (np.mean((1/x) * y) - np.mean(1/x) * np.mean(y)) / (np.mean((1/x)**2) - (np.mean(1/x))**2)
c = (np.mean(y) * np.mean((1/x)**2) - np.mean((1/x) * y)*np.mean(1/x))  / (np.mean(1/x**2) - (np.mean(1/x))**2)
sigmaG = np.sqrt(np.abs(1/5 * 1/(np.mean((1/x)**2) - (np.mean(1/x))**2) * h_uncert**2))
sigmaC = np.sqrt(np.abs(1/5 * (np.mean((1/x**2))/(np.mean((1/x)**2) - np.mean(1/x)**2) * h_uncert**2)))
chiSqu = np.sum((m*1/x + c - y)**2/(h_uncert)**2)
reduced_chi_squared = chiSqu/(len(y)-2)
print("slope = ", m, "+/-", sigmaG)
print("intercept = ", c, "+/-", sigmaC)
print("Chi-Square = ", chiSqu)
print("Reduced Chi-Square = ", reduced_chi_squared)


## calculating spring constant
k = (2*981)/(l0-l1)**2 * m
print("k = ", k, "g/s^-2")


plt.plot(1/x, m*1/x + c)
plt.errorbar(1/x, y, yerr = heightUncert, fmt = 'b.', markersize=3, capsize=2, alpha = 0.8)
plt.title("Least squares fit of height reached versus 1/mass of APT")
plt.xlabel("1/Mass of APT / g^-1")
plt.ylabel("Height reached / cm")
plt.text(0.028, 51.5, f"Chi-squ value = {chiSqu}", fontsize=10, bbox=dict(facecolor='white', alpha=1))
plt.text(0.028, 48, f"Reduced Chi-squ value = {reduced_chi_squared}", fontsize=10, bbox=dict(facecolor='white', alpha=1))
plt.grid()
plt.savefig("varying_mass_inverse_plot", dpi=600)
plt.show()

