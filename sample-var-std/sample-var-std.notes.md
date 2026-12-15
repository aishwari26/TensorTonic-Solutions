ok so talking about the variance so like when whenever we take out the average of the points given and whatever the average comes from that average the given data points are at like if the data points are very far from that average then we call that phenomena as variance





Variance is all about how spread out data points are from the mean (average). If the points are clustered tightly around the average, variance is small; if they're scattered far away, variance is large.



- **Points close to the average** ----&gt; **Small (low) variance** (data is consistent and tightly grouped).
- **Points far from the average** -----&gt; **Large (high) variance** (data is widely spread out).
- **All points equal to the average** -----&gt; **Zero variance** (no spread at all).





**Standard deviation is just the square root of variance.** It tells you, on average, **how far away your data points are from the mean, using the exact same units as your original data**.





**Why we need it (in simple terms)**

- **The problem with variance:** When you calculate variance, you square the distances, which messes up the units (for example, turning "meters" into "square meters" or "marks" into "squared marks").
- **The fix:** Standard deviation takes the square root of the variance to undo that squaring, bringing the number back to a normal, readable scale.

**Quick Example**

Imagine you are measuring student heights in **cm**, and the average height is **170 cm**:

- **Variance** might be **25 cm2** (hard to picture what "square centimeters" of height means).
- **Standard deviation** is square root of 25 is **5 cm** (super easy to understand—most students are within about 5 cm of 170 cm).

Just like variance:

- **Small standard deviation** = data points are clustered close to the average.
- **Large standard deviation** = data points are spread far away from the average.





NumPy automatically performs **element-wise subtraction**.

Let's take an example:

```
y = np.array([2, 4, 6])mea = 4
```

Now we write:

```
devi = y - mea
```

What happens internally?

NumPy subtracts `4` from **each element**:

```
[2 - 4, 4 - 4, 6 - 4]

= [-2, 0, 2]
```



So:

```
devi = [-2, 0, 2]
```



y = np.asarray(x, dtype=float)

mea = float(np.mean(y))
`np.asarray()` converts the list into a NumPy array.

- `np.mean(y)` calculates the average.
- `float()` converts the result into a regular Python float.


`devi` becomes:

```
[-2., 0., 2.]
```

It is a NumPy array!

Therefore:

```
sqr = devi * devi
```

NumPy multiplies corresponding elements:

```
[-2 × -2, 0 × 0, 2 × 2]

= [4., 0., 4.]
```

**Remember:** The operation `y - mea` produces a new NumPy array. That's why `devi * devi` works element-wise. 😊
## **using only numpy the code can be**