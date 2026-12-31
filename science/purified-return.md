# Returning the correlations with a reference

[Overview](../README.md) · [Starting result](result.md) · [Finite check](../verification/check_purified_return.py)

## A different return test

Keep the [exact communication rules](result.md). Let an inaccessible reference purify the input catalyst σ by a vector ψ. After each message measure the squared overlap of the returned registers and reference with ψ. Minimize the worst-message **infidelity** δ. For fixed k ≥ 2 and D tending to infinity,

```math
\delta\sim\frac{\pi^2}{(\log_k D)^2}.
```

This also holds if the catalyst is required to be pure. The earlier trace distance for the two accessible registers charges a different loss.

## A coherent success amplitude

For each label x take Kraus operators of the correct-decision branch Tₓ. Write the overlaps of their actions on ψ with ψ as a vector. Its squared norm is the return fidelity since decoding is exact. Contract the Kraus list against a unit vector aligned with these overlaps. The resulting operator Aₓ has nonnegative real overlap equal to the square root of that fidelity. Completing the vector to a unitary on Kraus indices shows that this single Kraus term is dominated as a completely positive map by Tₓ. In particular Aₓ is a contraction on the catalyst, acting trivially on the reference.

Average Aₓ uniformly to obtain A. Then Re⟨ψ|A⊗I|ψ⟩ ≥ √(1−δ). For every positive integer h,

```math
\|A^h\|^2\le D/k^h.
```

Indeed expand the power as the average of products for independent messages. On any unit input, convexity bounds the squared norm by the mean squared norm of those products, at most the probability of h correct outputs in succession. The [dimension argument](result.md) applies to **every** starting joint state independent of the word. Bob ultimately measures a space of dimension at most D k^h to distinguish k^(2h) equiprobable strings. No perfect reuse on the perturbed inputs was assumed.

## The sharp path constant

Put T=A⊗I and B=(I−T†T)^(1/2). The map taking a vector v to the sequence with entries B T^j v for j ≥ 0 is an isometry by telescoping and the power bound. It intertwines T with the left shift. On ψ, the norm of the tail from index h is at most √(D/k^h). Truncation changes the real shift overlap by at most twice this quantity. On h consecutive levels the real part of the shift has largest eigenvalue cos(π/(h+1)), by the sine eigenvectors of a path with off-diagonal entries 1/2. Therefore

```math
\sqrt{1-\delta}\le\cos\!\left(\frac{\pi}{h+1}\right)+2\sqrt{D/k^h}.
```

Take h = ceil(log_k D + 8 log_k(log_k D)) for large D. The remainder is of smaller order than 1/h². Squaring yields the lower constant.

## Coherent stack

Give each side the orthogonal direct sum of spaces of dimensions kʲ for j=0,…,m, taking the largest m fitting in D. Put amplitude √(2/(m+1)) sin(πj/(m+1)) on the maximally entangled vector of each sector j=1,…,m. Locally factor its first k-level pair out, shifting the remaining register to sector j−1. This is an isometry on occupied inputs because different target sectors remain orthogonal. The extracted pair factors from the residual superposition. Use it for ordinary dense coding. The returned state overlaps the initial one by exactly cos(π/(m+1)), independently of the message. Since m = log_k D + O(1), this attains the coefficient. There is no classical measurement of stack length.
