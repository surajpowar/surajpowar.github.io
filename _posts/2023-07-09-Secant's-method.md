---
title: "Secant Method for Approximation"
author: Suraj Powar
date: 2023-07-09
layout: post
mathjax: true
categories: media
summary: "Approximate a root from two points when the derivative is unavailable."
permalink: "/media/2023/07/09/Secant's-method.html"
---

If we recall from the [Newton's Method](/media/2023/06/23/Newton's-method.html), the root was determined by the first order Taylor's Series expansion.

$$F(x) = f(x_0) + f'(x_0) (x - x_0)$$

We can determine the root by determining the linear function which corresponds to a line that connects two points on the graph of the function $$f(x)$$.

We know that if a line passing through two points say $$(a_0, b_0)$$ and $$(a_1, b_1)$$, the equation of that line is given by,

$$y = b_0 + \frac{b_{1} - b_{0}}{a_{1} - a_{0}} (x - a_{0})$$

So, let us consider $$(a_0, f(a_0))$$ and $$(a_1, f(a_1))$$, be two points on the graph of $$f(x)$$

$$y = F(x) $$
$$y = f(a_0) + \frac{f(a_{1}) - f(a_{0})}{a_{1} - a_{0}} (x - a_{0})$$

The secant line crosses the horizontal axis at the next estimate, $$a_2$$.

$$0 = f(a_0) + \frac{f(a_{1}) - f(a_{0})}{a_{1} - a_{0}} (a_2 - a_{0})$$

$$a_2 = a_0 - f(a_0) \frac{a_1 - a_0}{f(a_1) - f(a_0)} $$

We can also interpret the above equation for more iteration in the form of,

$$a_{n+1} = a_n -  f(a_n) \frac{a_n - a_{n - 1}}{f(a_n) - f(a_{n - 1})} $$

Near a simple root, the secant method can converge faster than bisection. It uses the two most recent approximations and can leave the original interval, so convergence is not guaranteed.

## Code

```python3

# Secant Method for Numerical Approximation
# Date: 07/7/2023

import numpy as np
import sympy as smp
import matplotlib.pyplot as plt
from sympy import *
from math import *

func =  lambda x : x**2 -2

init_guess_1 = 1

init_guess_2 = 2

error = 0.00001

step = 1

condition = True

while condition:
    if func(init_guess_1) == func(init_guess_2):
        raise ValueError("Horizontal secant")

    init_guess_3 = init_guess_1 - ((init_guess_2 - init_guess_1)*func(init_guess_1))/ (func(init_guess_2) - func(init_guess_1))
    init_guess_1 = init_guess_2
    init_guess_2 = init_guess_3
    step = step + 1

    if step > 1000:
        print("Not convergent")
        break

    condition = abs(func(init_guess_3)) > error

print(init_guess_3)


xvals = np.linspace(-2, 6, num=100)
yvals = func(xvals)
plt.plot(xvals,yvals, label = "y = x^2 - 2")
plt.plot(float(init_guess_3), float(func(init_guess_3)), "o", label = float(init_guess_3))
plt.title("Secant Method for Numerical Approximation")
plt.legend()
plt.show()

```

## Output

![Secant method](/assets/Figure_3.png)

Thank you for reading.
