"""SVD approximation and the assignment's idealized storage/error measures."""
import numpy as np

def rank_k_approx(A, k):
    """Return the best rank-at-most-k approximation in Frobenius norm."""
    A = np.asarray(A, dtype=float)
    if A.ndim != 2 or not np.isfinite(A).all():
        raise ValueError("A must be a finite 2-D matrix")
    if not isinstance(k, (int, np.integer)) or not 0 <= k <= min(A.shape):
        raise ValueError("k must be an integer between zero and min(A.shape)")
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    return (U[:, :k] * s[:k]) @ Vt[:k, :]

def storage(m, n, k):
    """Number of scalar values in the three truncated SVD factors."""
    return k * (m + n + 1)

def compression_ratio(m, n, k):
    """Original value count / factor value count (not file compression)."""
    return (m * n) / storage(m, n, k)

def rel_error(A, B):
    """Relative Frobenius error; zero reference gives 0 or infinity."""
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    if A.shape != B.shape:
        raise ValueError("A and B must have the same shape")
    denom = np.linalg.norm(A)
    num = np.linalg.norm(A - B)
    return num / denom if denom else (0.0 if num == 0 else np.inf)

def predicted_error(s, k):
    """Relative error from discarded singular values, before clipping."""
    s = np.asarray(s, dtype=float)
    total = np.sum(s**2)
    return np.sqrt(np.sum(s[k:]**2) / total) if total else 0.0


def k_for_error(s, target):
    """Smallest positive rank with predicted relative error <= target."""
    s = np.asarray(s, dtype=float)
    if s.ndim != 1 or len(s) == 0 or not np.isfinite(s).all() or np.any(s < 0):
        raise ValueError("s must be a nonempty finite nonnegative spectrum")
    if np.any(np.diff(s) > 0):
        raise ValueError("singular values must be in descending order")
    if not np.isfinite(target) or not 0 <= target <= 1:
        raise ValueError("target must be between 0 and 1")
    for k in range(1, len(s) + 1):
        if predicted_error(s, k) <= target:
            return k
