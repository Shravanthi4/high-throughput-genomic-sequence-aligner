import argparse
import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict

from backend.algorithms import ScoringScheme, smith_waterman

MAX_REQUEST_BYTES = 1024 * 1024


class AlignmentRequestHandler(BaseHTTPRequestHandler):
    def _send_json(self, status: HTTPStatus, body: Dict[str, Any]) -> None:
        encoded_body = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded_body)))
        self.end_headers()
        self.wfile.write(encoded_body)

    def _read_json(self) -> Dict[str, Any]:
        try:
            content_length = int(self.headers.get("Content-Length", ""))
        except ValueError as error:
            raise ValueError("Content-Length must be a valid integer") from error

        if content_length < 0:
            raise ValueError("Content-Length cannot be negative")
        if content_length > MAX_REQUEST_BYTES:
            raise OverflowError("Request body exceeds the 1 MiB limit")

        try:
            payload = json.loads(self.rfile.read(content_length))
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise ValueError("Request body must contain valid JSON") from error
        if not isinstance(payload, dict):
            raise ValueError("Request body must be a JSON object")
        return payload

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send_json(HTTPStatus.OK, {"status": "ok"})
        elif self.path == "/":
            self._send_json(
                HTTPStatus.OK,
                {
                    "name": "Genomic Sequence Alignment API",
                    "health": "/health",
                    "alignment": "POST /align",
                },
            )
        else:
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

    def do_POST(self) -> None:
        if self.path != "/align":
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
            return

        try:
            payload = self._read_json()
            sequence_a = payload.get("sequence_a")
            sequence_b = payload.get("sequence_b")
            if not isinstance(sequence_a, str) or not isinstance(sequence_b, str):
                raise ValueError("sequence_a and sequence_b must be strings")

            scoring_payload = payload.get("scoring")
            if scoring_payload is None:
                scoring = ScoringScheme()
            else:
                if not isinstance(scoring_payload, dict):
                    raise ValueError("scoring must be a JSON object")
                allowed_scores = {
                    "match_score",
                    "mismatch_penalty",
                    "gap_penalty",
                }
                unknown_scores = set(scoring_payload) - allowed_scores
                if unknown_scores:
                    raise ValueError(
                        "Unknown scoring field(s): "
                        + ", ".join(sorted(unknown_scores))
                    )
                if any(
                    not isinstance(value, int) or isinstance(value, bool)
                    for value in scoring_payload.values()
                ):
                    raise ValueError("scoring values must be integers")
                scoring = ScoringScheme(**scoring_payload)

            result = smith_waterman(sequence_a, sequence_b, scoring)
        except OverflowError as error:
            self._send_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": str(error)})
            return
        except (TypeError, ValueError) as error:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(error)})
            return

        self._send_json(
            HTTPStatus.OK,
            {
                "score": result.score,
                "aligned_sequence_a": result.aligned_sequence_a,
                "aligned_sequence_b": result.aligned_sequence_b,
                "start_a": result.start_a,
                "end_a": result.end_a,
                "start_b": result.start_b,
                "end_b": result.end_b,
            },
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the local alignment API.")
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.environ.get("PORT", "8000")),
        help="localhost port to listen on (default: 8000)",
    )
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("--port must be between 0 and 65535")

    server = ThreadingHTTPServer(("127.0.0.1", args.port), AlignmentRequestHandler)
    print(
        "Alignment API listening at http://127.0.0.1:{}/".format(
            server.server_address[1]
        ),
        flush=True,
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()