# Which state must the receiver return?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 3 and 6.

A Bell pair makes the four messages distinguishable. To treat it as borrowed entanglement, include every storage level in the input and returned states. Mixtures can hide all but a boundary term when a stack is shifted.

The first 8 steps establish the objects needed to ask **which state must the receiver return?** The remaining 22 develop the argument for **how does dimension limit a repeatable message?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Specify the two catalyst registers and the one-way channel.

**M02** · Count classical labels available from one bare transmission.

**M03** · Write the normalized maximally entangled pair of local dimension k.

**M04** · Construct all shifts and phases of Alice’s half.

**M05** · Check orthogonality within and across shifts.

**M06** · Compute the Bell-basis decoding probability for a single pair.

**M07** · Define worst-message disturbance of the returned joint state.

**M08** · Compare joint distance with the distance of individual shares.

## How does dimension limit a repeatable message?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Fit an integer number of k-level slots into D levels.

**M10** · Write the pure stack of each possible length.

**M11** · Compute the overlap of two different stack lengths.

**M12** · Average over stack lengths without a classical length flag.

**M13** · Show the first pair factors out of the mixed state.

**M14** · Trace away the pair consumed in decoding.

**M15** · Implement local shifts and append two independent zero states.

**M16** · Cancel the interior terms of the returned mixture.

**M17** · Diagonalize an endpoint projector difference.

**M18** · Derive the finite disturbance of the stack protocol.

**M19** · Define the correct-message quantum operation on arbitrary input.

**M20** · Distinguish success on the initial and returned catalysts.

**M21** · Build the backwards effect for a word of two labels.

**M22** · Extend the effect recursion to h labels.

**M23** · Use trace distance on normalized inputs to bound the success loss.

**M24** · Move Bob’s local processing to the end of all transmissions.

**M25** · Bound the dimension available to his final measurement.

**M26** · Sum decoding POVM traces over all message words.

**M27** · Optimize the repetition count at fixed alphabet size.

**M28** · Take the growing-alphabet limit between neighboring powers.

**M29** · Check the small stacks by direct partial tracing.

**M30** · Explain why a requirement to preserve a purification changes the problem.

**Application.** Compare successive residual stocks as channels on entangled inputs. Use repetition to test how much entanglement can be generated before the return error accumulates. [Check the argument](../science/mixed-catalyst.md).

[Return to the result](../README.md)

## Returning a mixed catalyst after weak gates

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, Chapters 3 and 6. Compare successive residual stocks as channels on entangled inputs. Use repetition to test how much entanglement can be generated before the return error accumulates. Then follow the [joint argument](../science/mixed-catalyst.md).

## Returning the correlations with a reference

Why does bounding the probability of decoding a long word also bound the norm of a power of a single coherent return operator?

[Starting result](../science/result.md) · [Solution](../science/purified-return.md) · [Finite example](../verification/check_purified_return.py)
