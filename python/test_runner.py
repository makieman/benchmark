import unittest

from runner import parse_benchmark_result


class ParseBenchmarkResultTests(unittest.TestCase):
    def test_parses_sorting_ranking(self):
        output = """
        === Sorting Benchmark Results ===
        Merge Sort
          Average time: 0.001200 seconds
        Ranking (fastest to slowest)
        Rank   Algorithm          Average time
        1      Merge Sort         0.001200 seconds
        2      Insertion Sort     0.500000 seconds
        3      Bubble Sort        1.200000 seconds
        """

        self.assertEqual(
            parse_benchmark_result(output),
            {
                "benchmark_type": "Sorting",
                "result": [
                    {"algorithm_name": "Merge Sort", "execution_time": 0.0012},
                    {"algorithm_name": "Insertion Sort", "execution_time": 0.5},
                    {"algorithm_name": "Bubble Sort", "execution_time": 1.2},
                ],
            },
        )

    def test_parses_searching_results_and_target(self):
        output = """
        === Searching Benchmark Results ===
        Target: 42
        Linear Search       Found          0.000010000 seconds
        Binary Search       Found          0.000000100 seconds
        """

        self.assertEqual(
            parse_benchmark_result(output),
            {
                "benchmark_type": "Searching",
                "result": [
                    {"algorithm_name": "Linear Search", "execution_time": 0.00001},
                    {"algorithm_name": "Binary Search", "execution_time": 0.0000001},
                ],
                "target": 42,
            },
        )

    def test_parses_matrix_result(self):
        output = """
        --- Matrix Benchmark ---
        Average time for matrix multiplication: 0.125000 seconds
        """

        self.assertEqual(
            parse_benchmark_result(output),
            {
                "benchmark_type": "Matrix",
                "result": [
                    {
                        "algorithm_name": "Matrix Multiplication",
                        "execution_time": 0.125,
                    }
                ],
            },
        )

    def test_parses_line_delimited_json_output(self):
        output = (
            '{"benchmark_type":"Sorting","algorithm_name":"Merge Sort",'
            '"execution_time":0.0012}\n'
            '{"benchmark_type":"Sorting","algorithm_name":"Bubble Sort",'
            '"execution_time":0.5}\n'
        )

        self.assertEqual(
            parse_benchmark_result(output),
            {
                "benchmark_type": "Sorting",
                "result": [
                    {"algorithm_name": "Merge Sort", "execution_time": 0.0012},
                    {"algorithm_name": "Bubble Sort", "execution_time": 0.5},
                ],
            },
        )

    def test_parses_searching_line_delimited_json_with_target(self):
        output = (
            '{"benchmark_type":"Searching","target":42,'
            '"algorithm_name":"Linear Search","execution_time":0.00001}\n'
            '{"benchmark_type":"Searching","target":42,'
            '"algorithm_name":"Binary Search","execution_time":0.0000001}\n'
        )

        self.assertEqual(
            parse_benchmark_result(output),
            {
                "benchmark_type": "Searching",
                "target": 42,
                "result": [
                    {"algorithm_name": "Linear Search", "execution_time": 0.00001},
                    {"algorithm_name": "Binary Search", "execution_time": 0.0000001},
                ],
            },
        )

    def test_rejects_unrecognized_output(self):
        with self.assertRaises(ValueError):
            parse_benchmark_result("benchmark failed")


if __name__ == "__main__":
    unittest.main()
