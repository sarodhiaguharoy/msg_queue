"""Regression tests for the Kafka topic initializer."""

from __future__ import annotations

import unittest
from unittest.mock import patch

import init_topics


class ConnectTests(unittest.TestCase):
    def test_connect_uses_kafka_python_3_compatible_options(self) -> None:
        admin_client = object()

        with patch.object(
            init_topics, "KafkaAdminClient", return_value=admin_client
        ) as client_factory:
            result = init_topics.connect("kafka.internal:19092", timeout_seconds=1)

        self.assertIs(result, admin_client)
        client_factory.assert_called_once_with(
            bootstrap_servers="kafka.internal:19092",
            client_id="legal-kafka-topic-initializer",
            request_timeout_ms=10_000,
        )
        self.assertNotIn(
            "api_version_auto_timeout_ms", client_factory.call_args.kwargs
        )


if __name__ == "__main__":
    unittest.main()
