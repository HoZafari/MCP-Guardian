from __future__ import annotations

import ipaddress
import socket
from urllib.parse import urlparse


class UnsafeEndpoint(ValueError):
    pass


def validate_server_endpoint(url: str, *, allow_private: bool = False) -> str:
    """Validate MCP server URL and reject local, private, and metadata destinations.

    DNS is resolved at validation time; callers must additionally pin/validate
    the resolved address at connection time to mitigate DNS rebinding (TOCTOU).
    """
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise UnsafeEndpoint("MCP server endpoint must be an absolute HTTPS URL")
    if parsed.username or parsed.password:
        raise UnsafeEndpoint("Credentials in endpoint URLs are prohibited")
    host = parsed.hostname.lower().rstrip(".")
    if host in {"localhost", "metadata.google.internal", "instance-data.ec2.internal"}:
        raise UnsafeEndpoint("Local and cloud metadata hostnames are prohibited")
    try:
        addresses = {ipaddress.ip_address(host)}
    except ValueError:
        try:
            addresses = {ipaddress.ip_address(item[4][0]) for item in socket.getaddrinfo(host, parsed.port or 443)}
        except OSError as exc:
            raise UnsafeEndpoint("Endpoint hostname could not be resolved") from exc
    if not addresses:
        raise UnsafeEndpoint("Endpoint resolved to no addresses")
    if not allow_private and any(not address.is_global for address in addresses):
        raise UnsafeEndpoint("Endpoint resolves to a non-public IP address")
    return url
