---
title: "Fourier Series"
author: Suraj Powar
date: 2024-04-07
layout: post
mathjax: true
categories: media
summary: "How do we find the Fourier coefficients, and why does the approximation give the same value at both ends?"
permalink: "/media/2024/04/07/Fourier-series.html"
---

In this blog, I am going to discuss Fourier series. Fourier series have a plethora of applications in physics, mathematics and engineering.

If you recall from my blog on [Newton’s method](/media/2023/06/23/Newton's-method.html), we made use of Taylor’s expansion to approximate a function in the neighborhood of a point. Let us say I wish to approximate a function on an interval and the only functions I am allowed to use, apart from a constant, are sines and cosines. How would I go about doing that?

Let us consider the function

$$f(x) = x^2 + \cos(e^x), \qquad -\pi \leq x \leq \pi.$$

Now, if I were to ask you whether we would need any sine terms to approximate the above function, what would your answer be?

I ask this because both the functions $$x^2$$ and $$\cos x$$ are even. However, if we substitute $$-x$$ in our function, we get

$$f(-x) = x^2 + \cos(e^{-x}).$$

For instance, $$f(1)$$ is approximately 0.088 and $$f(-1)$$ is approximately 1.933. If we were to use only cosines, we would end up with the same value at both these points. So, we do need the sine terms.

## Derivation

Let us denote the approximation by $$S_N(x)$$, where

$$S_N(x)=\frac{a_0}{2}+\sum_{n=1}^{N}\left[a_n\cos(nx)+b_n\sin(nx)\right].$$

The question now is, how do we determine the coefficients?

Let us start with the constant term. Integrating both sides over the interval $$[-\pi,\pi]$$, we observe that the integral of each of the sine and cosine terms is zero. Hence,

$$\int_{-\pi}^{\pi} S_N(x)\,dx=\frac{a_0}{2}(2\pi).$$

We would like the average value of our approximation to be the same as that of the given function. Equating the two integrals, we get

$$\frac{a_0}{2}=\frac{1}{2\pi}\int_{-\pi}^{\pi}f(x)\,dx.$$

For our example this value is approximately 3.69194. So, if you were to stop here and plot the approximation, all you would see is a horizontal line.

How do we go about determining, say, $$a_2$$?

Let us multiply both sides of the expression for $$S_N(x)$$ by $$\cos(2x)$$ and integrate over the same interval. Consider the term containing $$a_1$$. If we recall the trigonometric identity

$$\cos x\cos(2x)=\frac{1}{2}\left[\cos x+\cos(3x)\right],$$

we can see that its integral is zero. Now let us do the same for the term containing $$a_2$$.

$$\cos^2(2x)=\frac{1}{2}\left[1+\cos(4x)\right].$$

Notice the 1 in the above expression. On integrating, we are left with

$$\int_{-\pi}^{\pi}\cos^2(2x)\,dx=\pi.$$

All the other cosine terms give us zero. The product of a sine and a cosine is an odd function and hence its integral over this interval is also zero. This property is referred to as orthogonality.

So, for $$N\geq 2$$, the only term that survives the integration is $$\pi a_2$$. Choosing the coefficient so that the integral of the error multiplied by $$\cos(2x)$$ is zero, we get

$$a_2=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\cos(2x)\,dx.$$

One can repeat the same procedure for any positive integer $$n$$ up to $$N$$. Multiplying by $$\cos(nx)$$ and $$\sin(nx)$$ respectively, we get

$$a_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\cos(nx)\,dx,$$

$$b_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\sin(nx)\,dx.$$

## Code

I have used the function `quad` from SciPy to evaluate the above integrals numerically. The first value returned by `quad` is the integral and the second is an estimate of the absolute error. This is why I have used `[0]` in the code.

```python
"""Approximate x² + cos(exp(x)) on [-π, π] with a Fourier series."""

import numpy as np
from scipy.integrate import quad
import matplotlib.pyplot as plt


def f(x):
    return x**2 + np.cos(np.exp(x))


x = np.linspace(-np.pi, np.pi, 2000)

series = np.full_like(
    x,
    quad(f, -np.pi, np.pi)[0] / (2 * np.pi)
)

for k in range(1, 15):

    a = quad(
        lambda t: f(t) * np.cos(k * t),
        -np.pi,
        np.pi
    )[0] / np.pi

    b = quad(
        lambda t: f(t) * np.sin(k * t),
        -np.pi,
        np.pi
    )[0] / np.pi

    series += a * np.cos(k * x) + b * np.sin(k * x)


plt.plot(x, series, label="Fourier approximation")
plt.plot(x, f(x), "r--", label="Original function")

plt.legend()
plt.show()
```

[Download the Python script](/fourier_series.py)

## Output

![Fourier Series Approximation](/assets/fourier.png)

If you look at the plot, you may wonder what happened to the blue curve on the left. For a good portion of the interval, the red curve is almost right on top of it.

Now look at the right hand side of the plot. As $$x$$ varies from $$-\pi$$ to 0, the argument of the cosine, namely $$e^x$$, varies from approximately 0.043 to 1. As $$x$$ varies from 0 to $$\pi$$, the same argument varies from 1 to approximately 23.14. We have covered the same distance on the x axis in both cases. However, the cosine has gone through more than three complete cycles in the second half alone.

In the code, `range(1, 15)` gives us the integers 1 through 14. Try changing 15 to 41 and plot the function again. You should be able to see the approximation follow the oscillations much more closely.

There is one more thing I would like you to try. Add the following two lines to the code just before `plt.show()`.

```python
print(f(x[0]), f(x[-1]))
print(series[0], series[-1])
```

For the original 14 harmonics, I get

```text
10.86867    9.46070
 9.84144    9.84144
```

I have rounded the values to five decimal places. Why are the two values in the second row the same?

If we substitute $$\pi$$ and $$-\pi$$ in our expression for $$S_N(x)$$, each sine term is zero and each cosine term has the same value at both ends. We could use a thousand terms and we would still have this problem.

When we repeat the graph of our function every $$2\pi$$ units, the right end of one copy meets the left end of the next. Since the two heights are different, we have a jump. At this jump, the Fourier series converges to the average of the two values,

$$\frac{f(-\pi)+f(\pi)}{2}\approx 10.16469.$$

So, what happens if we get rid of the cosine in our original function and simply use $$f(x)=x^2$$? I will leave this one to you. Before you run the code, see if you can tell what the values of all the $$b_n$$ coefficients should be.

Hope this was helpful. Thank you for reading.
