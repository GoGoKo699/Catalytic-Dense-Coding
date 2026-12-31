# Reproduction

## [Exact messages and approximate return](../science/result.md)

Run `python3 verification/check.py` from the repository root with Python 3.11 and numpy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## Purified return

[Proof](../science/purified-return.md) · [Script](check_purified_return.py)

Diagonalizes the path and compares the sine stack with uniform amplitudes. This tests the attainable fidelity and the spectral factor independently of the iterative coding bound.

Run with Python 3.11 or later with NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_purified_return.py
```

Expected output follows.

```text
3 8.0
9 9.54915
30 9.835863
100 9.866422
```
