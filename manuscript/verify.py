from itertools import product
from math import comb, gcd


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def differences(prime, limit):
    profile = (1,) + (0,) * (prime - 1)
    yield profile
    for _ in range(limit):
        profile = tuple(value - profile[index - 1] for index, value in enumerate(profile))
        yield profile


def binomial_profile(prime, order):
    profile = [0] * prime
    for exponent in range(order + 1):
        profile[exponent % prime] += (-1) ** exponent * comb(order, exponent)
    return tuple(profile)


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def main():
    profiles_checked = 0
    minima_checked = 0
    for prime in PRIMES:
        contents = []
        for order, profile in enumerate(differences(prime, 24)):
            content = gcd(*profile)
            contents.append(content)
            if order == 0:
                assert content == 1
                continue
            assert profile == binomial_profile(prime, order), (prime, order)
            assert sum(profile) == 0, (prime, order)
            assert content == prime ** ((order - 1) // (prime - 1)), (prime, order)
            profiles_checked += 1
        for controls, total in product(range(1, 5), range(1, 17)):
            minimum = None
            for orders in compositions(total, controls):
                mixed_content = 1
                for order in orders:
                    mixed_content *= contents[order]
                if minimum is None or mixed_content < minimum:
                    minimum = mixed_content
            exponent = max(0, (total - 1) // (prime - 1) - controls + 1)
            assert minimum == prime ** exponent, (prime, controls, total)
            minima_checked += 1
    print(f'{profiles_checked} cyclic profiles and {minima_checked} mixed minima match the exact gcd formulas.')


if __name__ == '__main__':
    main()
