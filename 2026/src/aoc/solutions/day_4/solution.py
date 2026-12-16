from ...solution import Solution as _Solution


class Solution(_Solution[list[str], int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=4,
            session_cookie=session_cookie,
        )

    def _validate(self, *, pattern: str, sequence: str) -> bool:
        """Validate that `pattern` matches `sequence` (repeated if necessary).

        Args:
            pattern (str): Pattern.
            sequence (str): Sequence.

        Returns:
            bool: Returns whether the pattern matches the sequence.
        """
        repeat = -(len(sequence) // -len(pattern))
        result = pattern * repeat

        for l, r in zip(sequence, result):
            if l == '?' or r == '?' or l == r:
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
            # reduceable to a single color; if not take longer subsequence
            vocab.remove('?')
            for pat_len in range(len(vocab), len(code) + 1):
                # check i-th letter of each subsequence
                for i in range(pat_len):
                    # check if the j-th subsequence of the i-th letter
                    last_code = '?'
                    invalid = False
                    for j in range(i, len(code), pat_len):
                        if code[j] == '?':
                            continue

                        if last_code == '?':
                            last_code = code[j]
                            continue

                        if code[j] != last_code:
                            invalid = True
                            break

                    if invalid:
                        break
                else:
                    # valid sequence found; validation optional
                    if self._validate(pattern=code[:pat_len], sequence=code):
                        instructions.append(pat_len)
                        break
            else:
                print(f'Could not find solution for {code!r}')

        return sum(instructions)

    def part_2(self, inputs: list[str]) -> int:
        new_input = ''.join(inputs)
        return self.part_1(inputs=[new_input])
