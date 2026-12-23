import unittest

from backend.algorithms import smith_waterman


class SmithWatermanAccuracyTests(unittest.TestCase):
    def test_alignment_and_score_match_known_small_example(self):
        result = smith_waterman("ACG", "ATG")

        self.assertEqual(result.score, 3)
        self.assertEqual(result.aligned_sequence_a, "ACG")
        self.assertEqual(result.aligned_sequence_b, "ATG")
        self.assertEqual((result.start_a, result.end_a), (0, 3))
        self.assertEqual((result.start_b, result.end_b), (0, 3))

        reconstructed_score = 0
        for base_a, base_b in zip(
            result.aligned_sequence_a, result.aligned_sequence_b
        ):
            if base_a == "-":
                reconstructed_score -= 2
            elif base_b == "-":
                reconstructed_score -= 2
            elif base_a.upper() == base_b.upper():
                reconstructed_score += 2
            else:
                reconstructed_score -= 1
        self.assertEqual(reconstructed_score, result.score)


if __name__ == "__main__":
    unittest.main()