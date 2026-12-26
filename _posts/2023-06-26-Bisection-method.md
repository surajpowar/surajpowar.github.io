---
title: "Bisection Method for Approximation"
author: Suraj Powar
date: 2023-07-01
layout: post
mathjax: true
categories: media
summary: "Find a root by repeatedly halving an interval where a continuous function changes sign."
permalink: "/media/2023/07/01/Bisection-method.html"
---

As we are well aware of the fact, that if we have a function say f, the process of root finding is essentially finding a value of x such that, $$ f(x) = 0$$

If the function equals to zero, then we say x is the root of a function. This method is based on the intermediate value theorem or also known as IVT for continuous function.

Let f be continuous on [a, b]. If f(a) and f(b) have opposite signs, the intermediate value theorem guarantees a point c between a and b with f(c) = 0.

One can observe that we do not need a derivative of a function to compute a bisection method. The idea is halving the interval till we find the root value of the function.


## Code

```python3
import numpy as np
import sympy as smp
import matplotlib.pyplot as plt
from sympy import *
from math import *

func =  lambda x : x**2 -2

a = 1
b = 3

if func(a)*func(b) > 0:
    raise ValueError("No sign change")
else:
    while ((b - a)/2) > 0.00001:
        m = (b + a)/2
        if func(m) == 0:
            break
        elif func(a)*func(m) < 0:
            b = m
        else:
            a = m

print(m)

xvals = np.linspace(-2, 6, num=100)
yvals = func(xvals)
plt.plot(xvals,yvals, label = "y = x^2 - 2")
plt.plot(m, func(m), "o", label = m)
plt.title("Bisection Method for Numerical Approximation")
plt.legend()
plt.show()

```

## Output


![Figure2](/assets/Figure_2.png)

Hope this was helpful.
