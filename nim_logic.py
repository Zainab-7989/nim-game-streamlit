def nim_sum(piles):
    result = 0
    for p in piles:
        result ^= p
    return result


def computer_move(piles):
    piles = piles.copy()  #  CRITICAL FIX

    n = nim_sum(piles)

    # Losing position → remove 1 from first non-zero pile
    if n == 0:
        for i in range(len(piles)):
            if piles[i] > 0:
                piles[i] -= 1
                return piles

    # Winning position → force nim-sum to zero
    for i in range(len(piles)):
        target = piles[i] ^ n
        if target < piles[i]:
            piles[i] = target
            return piles
