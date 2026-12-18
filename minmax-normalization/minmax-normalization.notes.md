### **Use NumPy from the beginning**

I recommend converting the input to a NumPy array **at the start**, rather than doing calculations with normal Python lists and converting at the end.





- `np.min()` finds the minimum.
- `np.max()` finds the maximum.
- `axis=axis` tells NumPy whether to calculate column-wise or row-wise.
- `keepdims=True` preserves the dimensions so NumPy can correctly apply the results to the original array through broadcasting.



**you don't need an **`if-else`** for axis 0 and axis 1.**

NumPy handles both automatically when you pass `axis` as a variable.

```
minimum = np.min(arr, axis=axis, keepdims=True)maximum = np.max(arr, axis=axis, keepdims=True)
```

- If `axis=0`, NumPy calculates column-wise.
- If `axis=1`, NumPy calculates row-wise.

So, you can use the **same code for both cases**. No separate conditions are needed.









Think of `keepdims=True` as: **"Don't remove the dimension after calculating the minimum or maximum. Keep it as 1."**

Let's take this matrix:

```
arr = np.array([    [1, 10],    [2, 20],    [3, 30]])
```

Its shape is `(3, 2)` — 3 rows and 2 columns.
### **Case 1: **,`axis=0`,** (column-wise)**

```
np.min(arr, axis=0)
```

Output:

```
[1, 10]
```

Shape: `(2,)`

But with:

```
np.min(arr, axis=0, keepdims=True)
```

Output:

```
[[1, 10]]
```

Shape: `(1, 2)`
### **Case 2: **,`axis=1`,** (row-wise)**

```
np.min(arr, axis=1)
```

Output:

```
[1, 2, 3]
```

Shape: `(3,)`

But with:

```
np.min(arr, axis=1, keepdims=True)
```

Output:

```
[[1], [2], [3]]
```

Shape: `(3, 1)`
### **Why do we need it?**

Because of something called **broadcasting**.

When you calculate:

```
scaled = (arr - minimum) / (maximum - minimum)
```

NumPy needs to align the dimensions correctly to apply each row's or column's minimum and maximum to the original matrix.

`keepdims=True` makes that alignment easier for both axes.









`[1, 10]` contains **1 row and 2 columns**, so its shape is `(1, 2)` when represented as a 2D array.

But NumPy treats `[1, 10]` as a 1D array with shape `(2,)`.

That's the difference:

- `[1, 10]` → shape `(2,)`
- `[[1, 10]]` → shape `(1, 2)`

`keepdims=True` keeps it in the second form.









but how it is 2,
#### 

Because `[1, 10]` contains **2 elements** and has only one dimension.

np.array([1, 10]).shape

# (2,)

Here, `2` means there are 2 elements along the only dimension.



But:

```
np.array([[1, 10]]).shape# (1, 2)
```

Here:

- `1` = 1 row
- `2` = 2 columns

**Remember:** NumPy counts the dimensions based on the array's structure (nesting), not just how we visually imagine rows and columns.













If a slice has range at most eps, return zeros for that slice.
#### 

This means **if the difference between the maximum and minimum values of a slice is smaller than or equal to **`eps`**, replace that entire slice with zeros.**

Let's break it down.

**1. What is a slice?**

A slice means the selected row or column that you're normalizing.

- `axis=0` → each column is a slice.
- `axis=1` → each row is a slice.

**2. What is range?**

Range=Maximum−Minimum  

For example, consider a column:

[5, 5, 5]

Range = 5 - 5 = 0.

Since the range is 0, return:

[0, 0, 0]

**3. What is **`eps`**?**

`eps` is a very small tolerance value.

For example, suppose `eps = 0.000001`.

Consider:

[5.0, 5.0000001, 5.0000002]

Its range is `0.0000002`, which is smaller than `eps`.

So, return zeros for the entire slice.

**The rule is:**

- If `maximum - minimum &lt;= eps` → return zeros.
- Otherwise → apply the Min-Max formula normally.

This also prevents division by zero or a very small denominator.









`rangee`** does not contain just one number for the entire matrix. It contains one range value for each slice.**

Let's take this matrix:

```
X = np.array([    [1, 10],    [2, 20],    [3, 30]])
```
### **Case 1: **,`axis=0`,** (column-wise)**

We have 2 columns, so we calculate 2 ranges.

Column                Minimum        Maximum           Range

1                            1                          3                      2

2                              10                      30                    20







Therefore:

```
rangee = [[2, 20]]
```
### **Case 2: **,`axis=1`,** (row-wise)**

We have 3 rows, so we calculate 3 ranges.

Row                     Minimum                  Maximum                  Range

1                             1                                10                                 9

2                               2                                 20                               18

3                                3                                  30                               27







Therefore:

```
rangee = [[9],          [18],          [27]]
```
### **Now understand this condition**

```
rangee &lt;= eps
```

NumPy checks **each range separately** and produces a Boolean array.

For example, if:

```
rangee = [[0, 20, 0.0000001]]eps = 0.000001
```

The result is:

```
[[True, False, True]]
```

So, the first and third slices need zeros, but the second slice should be normalized normally.

**The important concept:** One range value per slice, and NumPy can check all those values at once. You don't need to process them one by one using a Python loop.





The **range is formed for all columns at once**, not one column at a time.

Suppose:

```
X = np.array([    [1, 10],    [2, 20],    [3, 30]])
```

You use `axis=0`, so NumPy works column-wise.

**Step 1: Calculate maximum and minimum**

```
maxi = [[3, 30]]mini = [[1, 10]]
```

**Step 2: Calculate the range**

```
rangee = maxi - mini
```

Output:

```
[[2, 20]]
```

Here:

- Column 1: 3 - 1 = 2
- Column 2: 30 - 10 = 20

**Step 3: Check the condition**

```
rangee &lt;= eps
```

Suppose `eps = 0.001`.

Output:

```
[[False, False]]
```

Both ranges are checked at once!

**Remember:** NumPy performs these operations on all the corresponding elements together. You don't need to write a loop for each column.





**NumPy supports element-wise operations on entire arrays at once (vectorization).** With normal Python lists, you would generally need a loop to calculate each range separately.





















`np.where()` follows this structure:

```
np.where(condition, value_if_true, value_if_false)
```

Your condition is:

```
condition = rangee &gt; eps
```

So:

```
safe_range = np.where(condition, rangee, 1.0)
```

Means:

- **True:** Range is greater than `eps` → keep the actual range.
- **False:** Range is too small → temporarily replace it with `1.0`.

**Example:**

```
rangee = [[2, 0]]condition = [[True, False]]
```

Result:

```
safe_range = [[2, 1]]
```

Why replace `0` with `1`? To avoid division by zero.

Later, the final `np.where()` replaces that slice's result with `0.0`.

**So, 1.0 is only a temporary replacement, not the final normalized value.**







- Column 1 has range `0` → must become zeros.
- Column 2 has range `20` → must be normalized normally.

We use `1.0` temporarily so column 1 doesn't cause division by zero.





Yes, correct! `X` contains all the original values.








### **1. Our input**

Suppose:

```
X = np.array([    [5, 10],    [5, 20],    [5, 30]])axis = 0eps = 0.000001
```

We are doing column-wise normalization.
### **2. Calculate maximum and minimum**

```
maxi = np.max(X, axis=0, keepdims=True)mini = np.min(X, axis=0, keepdims=True)
```

Results:

```
maxi = [[5, 30]]mini = [[5, 10]]
```
### **3. Calculate the range**

```
rangee = maxi - mini
```

Result:

```
rangee = [[0, 20]]
```

Notice:

- Column 1: 5 - 5 = 0
- Column 2: 30 - 10 = 20
### **4. Check the condition**

```
condition = rangee &gt; eps
```

Result:

```
condition = [[False, True]]
```

Why?

Column 1 has range 0, which is too small. Column 2 has range 20, which is large enough.
### **5. Now comes **,`safe_range`

```
safe_range = np.where(condition, rangee, 1.0)
```

Result:

```
safe_range = [[1, 20]]
```

Notice what happened:



Column             Condition           Original range              Safe range

1                           False                     0                                   1

2                             True                     20                                  20















**Why did we replace 0 with 1?**

Because we cannot divide by zero.

For the second column, we kept 20 because it is a valid range.
### **6. Apply the Min-Max formula**

Normally, the formula is:

\[ x'=\frac{x-x_{\min}}{x_{\max}-x_{\min}} \]

But we use `safe_range` in the denominator:

```
normali = (X - mini) / safe_range
```

Let's calculate:

For column 1:

\[ (5-5)/1 = 0 \]

\[ (5-5)/1 = 0 \]

\[ (5-5)/1 = 0 \]

For column 2:

\[ (10-10)/20 = 0 \]

\[ (20-10)/20 = 0.5 \]

\[ (30-10)/20 = 1 \]

So:

```
normali = [    [0, 0],    [0, 0.5],    [0, 1]]
```
### **7. Finally, produce the required output**

```
result = np.where(condition, normali, 0.0)
```

Result:

```
result = [    [0, 0],    [0, 0.5],    [0, 1]]
```

The first column stays zero because its range was too small. The second column keeps its normalized values.
### **The most important thing to understand**

**Why **`safe_range`**?**

Because we need to avoid division by zero while calculating normalization.

- When the range is valid, `safe_range` contains the actual `max - min`.
- When the range is too small, it temporarily contains `1`.
- The final `np.where()` replaces that slice with zeros.













Suppose:

```
condition = [[False, True]]
```

And:

```
normali = [    [0, 0],    [0, 0.5],    [0, 1]]
```

When you write:

```
result = np.where(condition, normali, 0.0)
```

NumPy applies the same condition to all three rows:



Row                    Column 1 (False)                   Column 2 (True)

1                               0.0                                        0

2                                 0.0                                         0.5

3                                    0.0                                       1







So the final result is:

```
[    [0, 0],    [0, 0.5],    [0, 1]]
```

**Remember:** The condition has one value per column, and NumPy automatically broadcasts it across all rows. That's why you don't need a loop.





`condition = rangee &gt; eps` means valid slices are normalized; slices with `rangee &lt;= eps` become zero.









Yes, correct! If you write:

```
condition = rangee &lt;= eps
```

Then you swap the values:

```
safe_range = np.where(condition, 1.0, rangee)
```

The final output also swaps:

```
result = np.where(condition, 0.0, normali)
```

The logic remains exactly the same.











But why we have not written equals to in the range greater than eps? Tell very shortly.
#### 

Because the question says **range at most **`eps` must become zero.

So:

- `rangee &lt;= eps` → zero.
- `rangee &gt; eps` → normalize.

That's why we use `&gt;` and not `&gt;=`. Equality belongs to the zero case.





Yes, you could write:

```
normali = (X - mini) / (maxi - mini)
```

But **that would divide by zero for slices whose range is 0 or too small**.

That's why we use `safe_range` in the normalization line.


**Your condition has two values:**

```
condition = [[False, True]]
```

These two values represent the two columns:

- Column 1 → False
- Column 2 → True

**2. Your normalized array has three rows:**

```
normali = [    [0, 0],    [0, 0.5],    [0, 1]]

```

np.where(

    [[False, True],

     [False, True],

     [False, True]],

    normali,

    0.0

)

[False, True]    # condition

[0, 0]           # normali

result
[0.0, 0]