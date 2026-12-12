## **What is the question asking?**

You are given a matrix in the form of a Python list.

For example:

```
A = [[1, 2, 3],     [4, 5, 6]]
```



For example:

- `1` moves from position `[0][0]` to `[0][0]`.
- `2` moves from `[0][1]` to `[1][0]`.
- `4` moves from `[1][0]` to `[0][1]`.

Notice that the row and column indices are swapped.



It simply means:

- Take the element from the original matrix at `[i][j]`.
- Put it in the new matrix at `[j][i]`.







**Step 1: Import NumPy**

```
import numpy as np
```

We use NumPy to create and work with arrays.

**Step 2: Define the function**

```
def transpose_matrix(A):
```

`A` is the input matrix.

**Step 3: Convert the input into a NumPy array**

```
arr = np.array(A)
```

Why?

Because the question requires us to return a NumPy array.

**Step 4: Get the number of rows and columns**

```
N, M = arr.shape
```

Remember our original matrix:

```
[[1, 2, 3], [4, 5, 6]]
```

It has:

- `N = 2` → number of rows.
- `M = 3` → number of columns.

`arr.shape` gives us `(2, 3)`.

**Step 5: Create a new empty matrix**



result = np.zeros((M, N), dtype=arr.dtype)



Why `(M, N)` instead of `(N, M)`?

Because transpose swaps the dimensions.

Original shape: `(2, 3)`

Required output shape: `(3, 2)`

`np.zeros()` creates an array filled with zeros, which we will fill with the original elements.



It creates a new array filled with zeros, but there's something important:

`dtype=arr.dtype` tells NumPy to **use the same data type as the original array**.



**Why do we need it?**

By default, `np.zeros()` creates a floating-point array. Using `dtype=arr.dtype` helps preserve the original array's data type.



**Remember: **`dtype=arr.dtype`** means *****create the new array using the same data type as the original array.***



**Step 6: Use two loops**

```
for i in range(N):    for j in range(M):
```

Why two loops?

Because we need to visit every element in the matrix.

- The outer loop visits each row.
- The inner loop visits each column.

**Step 7: Swap the positions**

```
result[j][i] = arr[i][j]
```

This is the most important line!

It takes an element from the original position `[i][j]` and places it at `[j][i]` in the new matrix.

**Step 8: Return the result**

```
return result
```

We return the new transposed NumPy array.











Look at this:

```
result = np.zeros((M, N))
```

Here:

- `M` tells NumPy how many rows to create.
- `N` tells NumPy how many columns to create.

For example, suppose `M = 3` and `N = 2`.

```
result = np.zeros((3, 2))
```

NumPy automatically creates:

```
[[0. 0.]
 [0. 0.]
 [0. 0.]]
```

That's **3 rows × 2 columns = 6 zeros**.

So, remember:

`np.zeros((M, N))`** automatically creates M × N elements, all initialized to zero.**

You don't need to tell it how many zeros separately.








##