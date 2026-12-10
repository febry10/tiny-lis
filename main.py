import os
from bisect import bisect_left as B

os.makedirs("/output", exist_ok=True)
for F in os.listdir("/input"):
    if F.endswith(".in"):
        D = list(map(int, open("/input/" + F).read().split()))
        T = D[0]
        i = 1
        O = []
        for _ in range(T):
            N = D[i]
            i += 1
            A = D[i:i + N]
            i += N
            L = []
            for X in A:
                J = B(L, X)
                if J == len(L):
                    L.append(X)
                else:
                    L[J] = X
            O.append(str(len(L)))
        open("/output/" + F[:-3] + ".out", "w").write("\n".join(O) + "\n")
