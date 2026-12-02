## **What Cosine Similarity Measures**

Cosine similarity measures the **angle** between two vectors, ignoring their magnitudes. Two vectors pointing in the same direction have cosine similarity of 1, regardless of whether one is twice as long as the other.

This makes it ideal for comparing documents, embeddings, or any data where the direction (relative proportions) matters more than the scale.





- `np.linalg.norm()` calculates the magnitude of a vector.



The question says **zero norm**, not a single zero element.
### **What does zero norm mean?**

The norm represents the magnitude (length) of a vector.

For example:

- `a = [0, 2, 3]` → norm is not zero.
- `a = [0, 0, 0]` → norm is zero.





Look at the cosine similarity formula:

\[ \frac{a\cdot b}{\|a\|\times\|b\|} \]

The denominator contains the magnitudes of both vectors.

If either magnitude is zero, we divide by zero, which is undefined.

**That's why the question specifically asks you to return **`0.0`** when either vector has zero norm.**

So your understanding of checking for zero was reasonable, but here we need to check whether the entire vector has zero magnitude, not whether it contains a zero element. ✅







- Checks whether either vector has zero norm and returns `0.0`.
- Calculates the dot product using `np.dot()`.
- Calculates vector magnitudes using `np.linalg.norm()`.
- Applies the cosine similarity formula.
- Converts the final result into a Python `float`.