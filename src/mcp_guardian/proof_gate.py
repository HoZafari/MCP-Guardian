"""Final-boundary proof gate for MCP tool invocations."""
from __future__ import annotations
import hashlib
import json
from typing import Any, Mapping, Protocol

class ProofVerifier(Protocol):
    def verify_and_consume(self, token: str, **context: Any) -> Any: ...

def canonical_input_digest(payload: Mapping[str, Any]) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()

def authorize_mcp_tool_call(verifier: ProofVerifier, token: str, *,
    subject: str, tenant: str, audience: str, server: str, tool: str,
    arguments: Mapping[str, Any], policy_version: str,
    approval_id: str, approval_digest: str) -> Any:
    """Verify a proof bound to one MCP server, tool name and argument object."""
    if not server or not tool or not tenant:
        raise ValueError("server, tool and tenant are required")
    payload = {"server": server, "tool": tool, "arguments": dict(arguments)}
    return verifier.verify_and_consume(token, subject=subject, tenant=tenant,
        audience=audience, tool=tool, action="invoke", resource=server,
        input_digest=canonical_input_digest(payload), policy_version=policy_version,
        approval_id=approval_id, approval_digest=approval_digest)
