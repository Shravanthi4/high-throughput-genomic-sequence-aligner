import unittest

from backend.algorithms import ScoringScheme, smith_waterman


class SmithWatermanTests(unittest.TestCase):
    def test_finds_exact_local_match_and_source_coordinates(self):
        result = smith_waterman("ACGT", "TTACGTAA")

        self.assertEqual(result.score, 8)
        self.assertEqual(result.aligned_sequence_a, "ACGT")
        self.assertEqual(result.aligned_sequence_b, "ACGT")
        self.assertEqual((result.start_a, result.end_a), (0, 4))
        self.assertEqual((result.start_b, result.end_b), (2, 6))

    def test_alignment_is_case_insensitive_and_preserves_input_case(self):
        result = smith_waterman("acgt", "TTACGTAA")

        self.assertEqual(result.score, 8)
        self.assertEqual(result.aligned_sequence_a, "acgt")
        self.assertEqual(result.aligned_sequence_b, "ACGT")

    def test_custom_scores_are_applied(self):
        result = smith_waterman(
            "ACG",
            "ATG",
            ScoringScheme(match_score=3, mismatch_penalty=-2, gap_penalty=-3),
        )

        self.assertEqual(result.score, 4)
        self.assertEqual(result.aligned_sequence_a, "ACG")
        self.assertEqual(result.aligned_sequence_b, "ATG")

    def test_no_positive_match_returns_empty_alignment(self):
        result = smith_waterman("AAAA", "TTTT")

        self.assertEqual(result.score, 0)
        self.assertEqual(result.aligned_sequence_a, "")
        self.assertEqual(result.aligned_sequence_b, "")
        self.assertEqual((result.start_a, result.end_a), (0, 0))
        self.assertEqual((result.start_b, result.end_b), (0, 0))

    def test_empty_sequence_returns_empty_alignment(self):
        result = smith_waterman("", "ACGT")

        self.assertEqual(result.score, 0)
        self.assertEqual(result.aligned_sequence_a, "")
        self.assertEqual(result.aligned_sequence_b, "")

    def test_non_string_sequence_is_rejected(self):
        with self.assertRaises(TypeError):
            smith_waterman("ACGT", None)


if __name__ == "__main__":
    unittest.main()