
# no library pure python.
def matmul(A,B):
    n, m, p = len(A), len(B), len(B[0])
    result = []
    for i in range(n):
        row = []
        for j in range(p):
            total = 0
            for k in range(m):
                total += A[i][k] * B[k][j]
            row.append(total)
        result.append(row)
    return result

# formula 
# total += A[i][k] * B[k][j]
# C sub i j equals the sum, from k equals zero to m minus one, of A sub i k multiplied by B sub k j.

def add_bias(M, b):
    result = []
    for row in M:
        new_row = []
        for j in range(len(row)):
            new_row.append(row[j] + b[j])
        result.append(new_row)
    return result

def relu(M):
    # keep the positive, turn the negative number into 0.
    result = []
    for row in M:
        new_row = []
        for v in row:
            if v > 0:
                new_row.append(v)
            else:
                new_row.append(0.0)
        result.append(new_row)
    return result

def feed_forward(x, w1, b1, w2, b2):

    hidden = add_bias(matmul(x, w1), b1)

    hidden = relu(hidden)

    out = add_bias(matmul(hidden, w2), b2)

    return out, hidden

def r(M):
    return [[round(v, 3) for v in row] for row in M]

X = [[0.5, 0.5], [0.706, 0.294], [0.588, 0.412]]
W1 = [[1, -1, 0.5, 0], [0, 1, -0.5, 1]]
b1 = [0.1, 0.0, 0.0, -0.2]
W2 = [[1, 0], [0, 1], [1, 1], [0.5, 0.5]]
b2 = [0.0, 0.0]

if __name__ == "__main__":
    out, hidden = feed_forward(X, W1, b1, W2, b2)
    pre = add_bias(matmul(X, W1), b1)
    words = ["the", "river", "bank"]
    print("input cards (from attention):", X, "\n")
    print("STEP 1 widen (before ReLU):")
    for w, row in zip(words, pre): print("   %-6s" % w, r([row])[0])
    print("STEP 2 after ReLU (negatives -> 0):")
    for w, row in zip(words, hidden): print("   %-6s" % w, r([row])[0])
    print("STEP 3 narrow = output cards:")
    for w, row in zip(words, out): print("   %-6s" % w, r([row])[0])
