# How much does an exact dense-coded message disturb its catalyst?

Alice sends one qubit to Bob. He must learn two classical bits with **zero decoding error**. They can start with a shared quantum state, but must return it as closely as possible.

For a catalyst with D levels on each side, the smallest worst-message trace distance to the initial joint state is asymptotic to **1/log₂ D**. A mixed stack of Bell pairs achieves the leading constant without a separate register recording how many pairs are available.

The converse reuses the returned state. If one message changed it too little, the same small catalyst could help transmit more distinguishable messages than fit in Bob’s accessible system.

## Explore the result

[Model, proof and references](science/result.md) · [Learning route](learning/README.md) · [Verification script](verification/check.py)

Run `python3 verification/check.py` with NumPy to test the dense-coding alphabet and the joint return by an explicit partial trace.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Returning a mixed catalyst after weak gates

A layer of n remote ZZ rotations of angle 1/n has optimal mixed catalyst log dimension of order 1/ε. The bound charges the joint return with the output and its reference.

[Derivation](science/mixed-catalyst.md) · [Weak-Ising-Gate-Cost](https://github.com/GoGoKo699/Weak-Ising-Gate-Cost)

## Returning the correlations with a reference

For exact k²-message dense coding at fixed k, the least worst-message infidelity to a purification of the catalyst is asymptotic to π²/log_k² D, attainable with a pure catalyst.

[Proof and scope](science/purified-return.md) · [Reproduce the calculation](verification/README.md#purified-return)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
