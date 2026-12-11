# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 12:19:59 2026

@author: 40401405
"""
# %% - Black Scholes Model

import numpy as np

import pandas as pd


import scipy.stats as sc_s

# %%

## , opt_type = "call"


def Black_Scholes(K,S,T,r,Vol,opt_type = "call"):
    """Black-Scholes price of European call or put"""
    D1 = (np.log(S/K) + (r + (Vol)**2/2)* T) / (Vol * np.sqrt(T) )
    D2 = D1 - Vol * np.sqrt(T)
    
    
    if opt_type == "call":
        return (S * sc_s.norm.cdf(D1)) - (K * sc_s.norm.cdf(D2) * np.exp(-r*T))
    elif opt_type == "put":
        return (K * np.exp(-r * T) * sc_s.norm.cdf(-D2)) - (S * sc_s.norm.cdf(-D1))
    
    else:
        raise ValueError("opt_type must be 'call' or 'put'")
        
price = Black_Scholes(100,79,2,0.05,0.3,"call")

print(f"Option price: {price:.2f}")

## 2 hours