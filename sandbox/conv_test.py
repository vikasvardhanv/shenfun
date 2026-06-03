from numpy import log
from matplotlib import pyplot as plt
import os
os.chdir('../demo')
from poisson1D import main

N = range(10, 200, 20)
error = {}
families = ('legendre', 'chebyshev', 'chebyshevu', 'ultraspherical')
for fam in families:
    error[fam] = []
    for i in range(len(N)):
        Error = main(N[i], fam, 0)
        error[fam].append(Error)
        if i == 0:
            print("Error          hmin           r       ")
            print("%2.8e %2.8e %2.8f" % (error[fam][-1], 1. / N[i], 0))
        else:
            # Compute the convergence rate between successive refinements.
            # Guard against log(0) when the error has converged to machine
            # precision (a zero error would otherwise raise a math domain
            # error / produce a NaN).
            prev_err = error[fam][-2]
            curr_err = error[fam][-1]
            if prev_err > 0 and curr_err > 0:
                r = log(curr_err / prev_err) / log(N[i - 1] / float(N[i]))
            else:
                r = 0
            print("%2.8e %2.8e %2.8f" % (curr_err, 1. / N[i], r))

    plt.loglog(N, error[fam], label=fam)

plt.legend()
plt.xlabel('N')
plt.ylabel('Error')
plt.show()
