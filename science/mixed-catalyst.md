# Returning a catalyst after a weak interaction

Consider n remote ZZ rotations, each with exponent coefficient $`1/n`$`. With LOCC and no initial shared resource except a mixed catalyst of local dimension D, require half-diamond error `$`\epsilon`$` relative to the ideal data channel tensored with that catalyst. The optimal `$`\log_2 D`$` is `$`\Theta(1/\epsilon)`$. This return criterion includes correlations with data and references. It does not protect a purification of the catalyst.

## A stack with variable consumption

The stack argument extends beyond dropping one pair per step. Suppose an initial finite stock is used repeatedly on fixed dummy inputs and $`\sigma_i`$` denotes its residual after i uses. Give the labs the uniform mixture of the first m residuals. If a real use on `$`\sigma_i`$` has joint error at most b from the desired channel tensored with `$`\sigma_{i+1}`$`, averaging raises the error by at most `$`1/m`$`. This follows from the endpoint difference `$`(\sigma_m-\sigma_0)/m`$. The index i need never be revealed.

For this gate take L a power of two between m and 2m. Sample L sites with replacement and apply a rotation of angle $`1/L`$` at each. The mean channel has error `$`O(1/L)`$` by first-order generator matching. A pair with amplitudes `$`\cos\theta,i\sin\theta`$ on the two matching labels implements a random signed rotation by local controlled Z and X readout. Each failure doubles the correction angle. At angle one spend a Bell pair for deterministic remote control. Stock twice the mean count over m uses for each stage. The chance of any shortage is exponentially small in m because even the final mean is m.

Why can the catalyst hold all these pairs? The sum of the 3/4 powers of the stock's squared Schmidt weights is at most exponential in m. A stage at angle $`\theta`$` has `$`2m/\theta`$` pairs and contributes at most `$`2m\sqrt{\theta}`$` to the logarithm before the Bell fallback. The geometric sum converges. Discarding words below `$`e^{-K m}`$` in probability costs exponentially little trace distance for large constant K. Removing used prefixes only increases a word's remaining product probability. Thus each set of residual counters needs at most `$`e^{K m}`$` basis labels, plus `$`O(\log^2 m)`$ counter bits.

For the untruncated stock the good sign histories leave the unused pairs independent of the data and sampled sites. Comparing on both sides to that full stock costs twice the truncation error. This establishes the required joint step bound and permits $`m`$` of order `$`1/\epsilon`$.

## A different repetition test

Give each lab a fresh local cat on all n sites for each use. The row acts as one logical ZZ rotation of angle one, creating an entangled pair with largest squared Schmidt weight $`q=\sin^2 1`$`. After h uses the ideal output projector must pass with probability at least `$`1-h\epsilon`$` by contractivity. LOCC with the initial catalyst has Schmidt number at most D, so this probability is at most `$`Dq^h`$`. Choosing h near `$`1/(2\epsilon)`$ proves the lower order.

[Weak Ising Gate Cost](https://github.com/GoGoKo699/Weak-Ising-Gate-Cost) supplies the logical input and gate primitives and gives the full dimension and error proof. The message-alphabet converse for a noiseless qudit does not directly apply when unrestricted classical communication is free.

[Companion analysis in Weak-Ising-Gate-Cost](https://github.com/GoGoKo699/Weak-Ising-Gate-Cost/blob/4d60a07228d02b76835885be404964dcb3b19385/science/mixed-catalyst.md). Track the two signs of a remote rotation. Bound the number of likely stock words after a random sequence of corrections.
