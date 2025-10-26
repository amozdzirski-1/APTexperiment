import numpy as np
import matplotlib.pyplot as plt

data = np.genfromtxt("APT_height_results.txt", dtype="float", delimiter=",", skip_header=1)
attempt = data[:, 0]
height = data[:, 1]
height_uncertainty = data[:, 2]
HEIGHT_UNCERT = 0.24
x = np.linspace(0, 7, 100)



mean_height = np.mean(height)
std_error_on_mean = HEIGHT_UNCERT / np.sqrt(len(height))
std_deviation = np.std(height, ddof=1)
variance = np.var(height, ddof=1)
print("mean height =", mean_height, "±", std_error_on_mean)
print("standard deviation =", std_deviation)
print("variance =", variance)



plt.errorbar(attempt, height, yerr=height_uncertainty, fmt='rx', ecolor='r', capsize=5)
plt.plot([1,7], [mean_height,mean_height], 'b-', label='Mean Height')
plt.plot([1,7], [mean_height-std_error_on_mean, mean_height-std_error_on_mean], 'b--', label='± standard error in the mean', alpha = 0.3)
plt.plot([1,7], [mean_height+std_error_on_mean, mean_height+std_error_on_mean], 'b--', alpha=0.3)
plt.savefig("APT_height_results.png", dpi=600)
plt.legend()
plt.xlabel("Attempt Number")
plt.ylabel("Measured Height /cm")
plt.title("Maximum height reached by APT per attempt")
plt.savefig("APT_height_results.png", dpi=600)
plt.show()


