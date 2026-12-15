from ...solution import Solution as _Solution


class Solution(_Solution[list[str], int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=4,
            session_cookie=session_cookie,
        )

    def _validate(self, *, pattern: str, sequence: str):
        repeat = -(len(sequence) // -len(pattern))
        result = pattern * repeat

        for l, r in zip(sequence, result):
            if l == '?' or l == r:
                continue
            return False
        return True

    def part_1(self, inputs: list[str]) -> int:

        instructions: list[int] = []
        for code in inputs:
            vocab = set(code)

            # single letter or all ?
            if len(vocab - {'?'}) <= 1:
                self._validate(pattern=next(iter(vocab)), sequence=code)
                instructions.append(1)
                continue

            # find subsequence with all colors known
            if '?' not in vocab:
                for i in range(len(vocab), len(code) + 1):
                    pattern = code[:i]
                    if set(pattern) != vocab:
                        continue

                    if not self._validate(pattern=pattern, sequence=code):
                        continue

                    instructions.append(i)
                    break
                continue

            # solve with question marks: take subsequences of length n
            # if we look at the i-th letter in all subequences they must be
            # reduceable to a single color; if not take subsequence of n+1
            vocab.remove('?')
            for pat_len in range(len(vocab), len(code) + 1):
                # i-th letter; for pattern of seq_len they must match
                letters = [
                    [code[j] for j in range(i, len(code), pat_len)]
                    for i in range(pat_len)
                ]

                # solve for i-th letter in pattern for ?
                for letter in letters:
                    # conflict of multiple colors
                    if len(set(letter) - {'?'}) > 1:
                        break
                else:
                    instructions.append(pat_len)
                    break
            else:
                print(f'Could not find solution for {code!r}')

        return sum(instructions)

    def part_2(self, inputs: list[str]) -> int:
        return 0
