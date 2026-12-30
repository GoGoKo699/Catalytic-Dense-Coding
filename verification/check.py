"""Dense coding and mixed stack checks. Python 3.10+ and NumPy."""
import numpy as np


def check(k, m):
    e = np.eye(k)
    bell = np.eye(k).reshape(-1)/np.sqrt(k)
    states = [sum(np.exp(2j*np.pi*b*t/k)*np.kron(e[(t+a)%k], e[t])
                  for t in range(k))/np.sqrt(k) for a in range(k) for b in range(k)]
    words = np.stack(states)
    assert np.linalg.norm(words@words.conj().T-np.eye(k*k)) < 1e-10
    P = []
    for length in range(m+1):
        v = np.ones(1)
        for i in range(m):
            v = np.kron(v, bell if i<length else np.kron(e[0],e[0]))
        P.append(np.outer(v,v))
    sigma = sum(P[1:])/m
    size = k**(2*(m-1))
    left = sigma.reshape(k*k,size,k*k,size).trace(axis1=0,axis2=2)
    returned = np.kron(left, np.diag([1.]+[0.]*(k*k-1)))
    delta = sum(abs(np.linalg.eigvalsh(returned-sigma)))/2
    assert abs(delta-np.sqrt(1-k**(-m))/m) < 1e-11
    assert delta < 1/m
    for h in range(2,5*m+10):
        assert 1-(h-1)*delta <= k**(m-h)+1e-11
    print("k, m, trace distance:", k,m,round(delta,10))


if __name__ == "__main__":
    for args in ((2,1),(2,2),(2,3),(2,4),(3,2)):
        check(*args)
