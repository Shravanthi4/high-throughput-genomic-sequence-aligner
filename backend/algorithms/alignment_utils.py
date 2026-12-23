from dataclasses import dataclass
from typing import Sequence

from .scoring import ScoringScheme


@dataclass(frozen=True)
class AlignmentTraceback:
    aligned_sequence_a: str
    aligned_sequence_b: str
    start_a: int
    start_b: int


def traceback_alignment(
    sequence_a: str,
    sequence_b: str,
    score_matrix: Sequence[Sequence[int]],
    end_a: int,
    end_b: int,
    scoring: ScoringScheme,
) -> AlignmentTraceback:
    """Trace a local alignment, preferring diagonal, then up, then left on ties."""
    if len(score_matrix) != len(sequence_a) + 1 or any(
        len(row) != len(sequence_b) + 1 for row in score_matrix
    ):
        raise ValueError("score matrix dimensions do not match the sequences")

    i, j = end_a, end_b
    aligned_a = []
    aligned_b = []

    while i > 0 and j > 0 and score_matrix[i][j] > 0:
        current_score = score_matrix[i][j]
        diagonal_score = (
            score_matrix[i - 1][j - 1]
            + scoring.score_pair(sequence_a[i - 1], sequence_b[j - 1])
        )

        if current_score == diagonal_score:
            aligned_a.append(sequence_a[i - 1])
            aligned_b.append(sequence_b[j - 1])
            i -= 1
            j -= 1
        elif current_score == score_matrix[i - 1][j] + scoring.gap_penalty:
            aligned_a.append(sequence_a[i - 1])
            aligned_b.append("-")
            i -= 1
        elif current_score == score_matrix[i][j - 1] + scoring.gap_penalty:
            aligned_a.append("-")
            aligned_b.append(sequence_b[j - 1])
            j -= 1
        else:
            raise ValueError("score matrix is inconsistent with the scoring scheme")

    return AlignmentTraceback(
        aligned_sequence_a="".join(reversed(aligned_a)),
        aligned_sequence_b="".join(reversed(aligned_b)),
        start_a=i,
        start_b=j,
    )