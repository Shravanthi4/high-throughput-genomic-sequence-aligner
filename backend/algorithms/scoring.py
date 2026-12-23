from dataclasses import dataclass


@dataclass(frozen=True)
class ScoringScheme:
    """Scores used by the linear-gap Smith-Waterman implementation."""

    match_score: int = 2
    mismatch_penalty: int = -1
    gap_penalty: int = -2

    def score_pair(self, base_a: str, base_b: str) -> int:
        """Return the case-insensitive score for a pair of sequence symbols."""
        if not isinstance(base_a, str) or not isinstance(base_b, str):
            raise TypeError("sequence symbols must be strings")
        return (
            self.match_score
            if base_a.upper() == base_b.upper()
            else self.mismatch_penalty
        )