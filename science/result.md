# Exact messages and approximate return

## Resources

Fix integers $`D\ge k\ge2`$. Alice and Bob share an arbitrary state σ of two D-dimensional registers, independent of the message. They can use local operations, product ancillas and fresh shared classical randomness independent of σ. No other preshared quantum system or correlated side information about a decomposition of σ is supplied. Alice has one noiseless k-level transmission to Bob. There is no additional signal in either direction.

For each of $`k^2`$ possible labels x, Bob must output x with probability one. The designated catalyst registers after the protocol have joint state $`\sigma_x`$ on their original local spaces. Define

```math
\epsilon=\max_x \tfrac12\|\sigma_x-\sigma\|_1,\qquad
\epsilon_*(D,k)=\inf_{\sigma,\,\mathrm{protocol}}\epsilon .
```

Returning local marginals alone would not detect the disappearance of a Bell pair. Returning an inaccessible purification is a stronger requirement than the joint return considered here. The distance averages over discarded randomness, while the maximum is over messages.

## Bounds and their limits

For every integer $`h\ge2`$ and $`m=\lfloor\log_k D\rfloor`$,

```math
\frac{1-D/k^h}{h-1}
\le\epsilon_*(D,k)\le\frac{\sqrt{1-k^{-m}}}{m}.
```

For fixed k as D grows, take $`h=\lceil\log_k D+\sqrt{\log_k D}\rceil`$. The numerator on the left tends to one, and both denominators are asymptotic to the same logarithm. Thus

```math
\epsilon_*(D,k)\sim\frac{1}{\log_k D}.
```

In particular k=2 gives exact transmission of two bits through a qubit. A second regime reveals a discrete dependence on storage. For any fixed positive integer m, if k grows with $`k^m\le D=o(k^{m+1})`$, the optimal disturbance tends to **1/m** by taking h=m+1. No interpolation at a fixed nonzero fraction of the next power is claimed.

## An unlabelled stack

Embed m pairs of k-level systems in the two catalyst registers using $`k^m`$ levels on each side. Write

```math
|\Phi_k\rangle=k^{-1/2}\sum_{t=0}^{k-1}|t,t\rangle,\qquad
|\psi_j\rangle=|\Phi_k\rangle^{\otimes j}\otimes |0,0\rangle^{\otimes(m-j)},
\quad P_j=|\psi_j\rangle\langle\psi_j|.
```

Use the mixed state $`\sigma=m^{-1}\sum_{j=1}^m P_j`$. The different stack lengths are generally **nonorthogonal**. They need no flag, because the first pair is always maximally entangled and factors from all remaining systems.

Label a message by $`a,b\in\{0,\ldots,k-1\}`$. On the first pair Alice maps her basis state $`|t\rangle`$ to $`e^{2\pi i bt/k}|t+a\bmod k\rangle`$ and sends that register. Bob holds both halves. States with different shifts have disjoint computational support and those with the same shift but different phases are orthogonal by the root sum. A measurement in this basis decodes with certainty.

Both parties remove their first slot, shift the rest to the left and append a local zero. This uses no message back to Alice. Every component $`P_j`$ returns as $`P_{j-1}`$. For every message the difference from the input is therefore $`(P_0-P_m)/m`$. Diagonalizing the difference of two pure projectors on their span yields

```math
\epsilon=\frac{\sqrt{1-|\langle\psi_0|\psi_m\rangle|^2}}{m}
=\frac{\sqrt{1-k^{-m}}}{m}.
```

## Repetition as a converse

After each use of an arbitrary allowed protocol, keep only the returned catalyst and the classical guess. For fixed true label x let $`\mathcal T_x`$ be the completely positive trace-nonincreasing map keeping the returned registers on the outcome where Bob guessed correctly. It is a mathematical branch, so Alice needs no indication of whether it occurred. Exact decoding on σ gives

```math
\mathcal T_x(\sigma)=\sigma_x,\qquad
\tfrac12\|\mathcal T_x(\sigma)-\sigma\|_1\le\epsilon.
```

We cannot assume successful decoding again on a perturbed catalyst. Instead, fix h messages and run the same devices h times with fresh randomness, feeding back only the two designated catalyst shares. Write $`F_j`$ for the effect on a starting catalyst for the event that all outputs from use j onward are correct. Explicitly,

```math
F_{h+1}=I,\qquad F_j=\mathcal T_{x_j}^\dagger(F_{j+1}).
```

Every F lies between zero and the identity. The last use alone succeeds on σ with probability one. For $`j\lt h`$,

```math
\mathrm{Tr}(F_j\sigma)
=\mathrm{Tr}(F_{j+1}\sigma_{x_j})
\ge\mathrm{Tr}(F_{j+1}\sigma)-\epsilon.
```

It follows that $`\Pr(\text{all correct})\ge1-(h-1)\epsilon`$ for every word. The proof compares two **normalized** inputs at each step. Correlations between the errors of different uses are allowed.

## A dimension test on the same experiment

Choose the word uniformly from $`k^{2h}`$ possibilities. Condition on independent shared randomness. All Bob’s processing can be postponed until he holds the h transmissions. His early operations act on his existing systems and have no outputs to Alice, so they commute as maps with Alice’s remaining local protocol. This remains true if he conditions on earlier guesses, since he can reproduce those choices locally at the end.

Bob’s ensemble before local decoding lives on his original D levels and h received k-level registers. Initially independent workspace is absorbed into the measurement. For any ensemble of density matrices $`\rho_w`$ on that space and decoding POVM $`M_w`$,

```math
\Pr(\text{all correct})
=k^{-2h}\sum_w\mathrm{Tr}(M_w\rho_w)
\le k^{-2h}\sum_w\mathrm{Tr}(M_w)=D/k^h .
```

Averaging over randomness preserves this bound. Combined with the repetition estimate it gives the finite lower bound. One use of the dimension argument rules out $`D\lt k`$ entirely. Taking h large enough also rules out exact return at finite D.

## Comparison

The one-pair operation is [Bennett and Wiesner’s dense coding](https://doi.org/10.1103/PhysRevLett.69.2881) in dimension k. [Communication with Quantum Catalysts](https://arxiv.org/abs/2406.14395), particularly its superdense coding section and Figure 9, studies performance gains with embezzling resources. Here the message is decoded perfectly for every label, and the loss being minimized is the catalyst’s joint trace distance. The lower bound covers arbitrary encodings without assuming separate entanglement extraction.

[Universal entanglement embezzlement](https://arxiv.org/abs/2303.17749) considers families enabling approximate state transformations. [Heralded Entanglement Borrowing](https://github.com/GoGoKo699/Heralded-Entanglement-Borrowing) studies a pure oscillator catalyst with a success branch. Our stack is mixed, the initial local dimension is the cost, and the allowed communication itself must convey the message. Small one-use disturbance does not imply arbitrarily many exact uses on the returned state.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check.py)

## Returning the correlations with a reference

For exact k²-message dense coding at fixed k, the least worst-message infidelity to a purification of the catalyst is asymptotic to π²/log_k² D, attainable with a pure catalyst. See the [derivation and assumptions](purified-return.md).
