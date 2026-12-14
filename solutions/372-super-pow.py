class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        MOD = 1337
        
        def power(base: int, exp: int) -> int:
            res = 1
            base %= MOD
            while exp > 0:
                if exp % 2 == 1:
                    res = (res * base) % MOD
                base = (base * base) % MOD
                exp //= 2
            return res

        res = 1
        a %= MOD
        for digit in b:
            res = (power(res, 10) * power(a, digit)) % MOD
        return res