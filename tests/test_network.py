import pytest
from mcp_guardian.network import UnsafeEndpoint, validate_server_endpoint


def test_requires_https():
    with pytest.raises(UnsafeEndpoint):
        validate_server_endpoint("http://example.com/mcp")


def test_blocks_localhost():
    with pytest.raises(UnsafeEndpoint):
        validate_server_endpoint("https://localhost/mcp")


def test_blocks_metadata_host():
    with pytest.raises(UnsafeEndpoint):
        validate_server_endpoint("https://metadata.google.internal/computeMetadata/v1")


def test_blocks_private_ip():
    with pytest.raises(UnsafeEndpoint):
        validate_server_endpoint("https://10.0.0.5/mcp")


def test_rejects_url_credentials():
    with pytest.raises(UnsafeEndpoint):
        validate_server_endpoint("https://user:pass@example.com/mcp")
