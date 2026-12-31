import numpy as np
for m in (3,9,30,100):
    a=np.arange(1,m+1)
    v=np.sqrt(2/(m+1))*np.sin(np.pi*a/(m+1))
    S=np.diag(np.ones(m-1),1)
    r=v@S@v
    assert abs(r-np.linalg.eigvalsh((S+S.T)/2)[-1])<1e-12
    assert r>np.ones(m)@S@np.ones(m)/m
    print(m,round((1-r*r)*(m+1)**2,6))
