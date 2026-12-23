from dataclasses import dataclass
from typing import Optional

from .scoring import ScoringScheme
from .alignment_utils import traceback_alignment


@dataclass(frozen=True)
class AlignmentResult:
    """A local alignment and its zero-based, half-open source coordinates."""

    score: int
    aligned_sequence_a: str
    aligned_sequence_b: str
    start_a: int
    end_a: int
    start_b: int
    end_b: int


def smith_waterman(
    sequence_a: str,
    sequence_b: str,
    scoring: Optional[ScoringScheme] = None,
) -> AlignmentResult:
    """Return the highest-scoring local alignment using linear gap penalties.

    The dynamic-programming matrix uses O(len(sequence_a) * len(sequence_b))
    time and memory. Input characters are matched case-insensitively, while
    aligned output retains the characters' original casing.
    """
    if not isinstance(sequence_a, str) or not isinstance(sequence_b, str):
        raise TypeError("sequences must be strings")
    if scoring is None:
        scoring = ScoringScheme()
    elif not isinstance(scoring, ScoringScheme):
        raise TypeError("scoring must be a ScoringScheme")

    rows = len(sequence_a) + 1
    columns = len(sequence_b) + 1
    score_matrix = [[0] * columns for _ in range(rows)]
    best_score = 0
    best_i = 0
    best_j = 0

    for i in range(1, rows):
        for j in range(1, columns):
            score = max(
                0,
                score_matrix[i - 1][j - 1]
                + scoring.score_pair(sequence_a[i - 1], sequence_b[j - 1]),
                score_matrix[i - 1][j] + scoring.gap_penalty,
                score_matrix[i][j - 1] + scoring.gap_penalty,
            )
            score_matrix[i][j] = score
            if score > best_score:
                best_score = score
                best_i = i
                best_j = j

    alignment_trace = traceback_alignment(
        sequence_a, sequence_b, score_matrix, best_i, best_j, scoring
    )
    return AlignmentResult(
        score=best_score,
        aligned_sequence_a=alignment_trace.aligned_sequence_a,
        aligned_sequence_b=alignment_trace.aligned_sequence_b,
        start_a=alignment_trace.start_a,
        end_a=best_i,
        start_b=alignment_trace.start_b,
        end_b=best_j,
    )