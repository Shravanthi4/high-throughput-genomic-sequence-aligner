import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from backend.main import AlignmentRequestHandler


class AlignmentApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(
            ("127.0.0.1", 0), AlignmentRequestHandler
        )
        cls.server_thread = threading.Thread(
            target=cls.server.serve_forever, daemon=True
        )
        cls.server_thread.start()
        cls.base_url = "http://127.0.0.1:{}".format(
            cls.server.server_address[1]
        )

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.server_thread.join()

    def test_health_endpoint(self):
        with urlopen(self.base_url + "/health") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.loads(response.read()), {"status": "ok"})

    def test_alignment_endpoint_returns_result_and_coordinates(self):
        request = Request(
            self.base_url + "/align",
            data=json.dumps(
                {"sequence_a": "ACGT", "sequence_b": "TTACGTAA"}
            ).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with urlopen(request) as response:
            result = json.loads(response.read())

        self.assertEqual(result["score"], 8)
        self.assertEqual(result["aligned_sequence_a"], "ACGT")
        self.assertEqual(result["aligned_sequence_b"], "ACGT")
        self.assertEqual((result["start_b"], result["end_b"]), (2, 6))

    def test_invalid_alignment_request_returns_bad_request(self):
        request = Request(
            self.base_url + "/align",
            data=b'{"sequence_a": 1, "sequence_b": "ACGT"}',
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with self.assertRaises(HTTPError) as error:
            urlopen(request)

        self.assertEqual(error.exception.code, 400)
        self.assertIn("must be strings", error.exception.read().decode("utf-8"))
        error.exception.close()


if __name__ == "__main__":
    unittest.main()
