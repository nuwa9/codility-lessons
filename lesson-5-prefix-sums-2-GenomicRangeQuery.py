def genomic_range_query(S, P, Q):
    genomic_map = { 'A': 1, 'C': 2, 'G': 3, 'T': 4 }
    S = [genomic_map.get(char) for char in S]
    result = []
    for K in range(0, len(P)):
        if P[K] < Q[K]:
            result.append(min(S[P[K]:Q[K]]))
        else:
            result.append(S[Q[K]])
    return result

print(genomic_range_query('CAGCCTACGTACGTATATCGATCGACACTACTACGGATCTGACTACTG', [2, 25, 0], [4, 35, 40]))