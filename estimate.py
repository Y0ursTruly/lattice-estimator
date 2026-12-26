from estimator.lwe_parameters import LWEParameters
from estimator.nd import UniformMod, DiscreteGaussian
from estimator import LWE, schemes #schemes are in estimator/schemes.py
from math import log2, sqrt
from estimator.reduction import RC, ADPS16

stddev=sqrt(1.0)
my_scheme = LWEParameters(n=1280, q=49370147, Xs=DiscreteGaussian(stddev), Xe=DiscreteGaussian(stddev)) #122 bit security
print("Running Estimator...")
my_estimate = LWE.estimate(my_scheme, red_cost_model=ADPS16(mode="quantum"))
best_my_scheme = min(my_estimate.values(), key=lambda x: x['rop'])
print("===========================")
print("My Security Estimate:", log2(best_my_scheme['rop']))
