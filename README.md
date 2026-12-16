# MCP Guardian

> **This repository is archived.** Its code moved into [AgentShield](https://github.com/HoZafari/AgentShield) as [`agentshield.mcp`](https://github.com/HoZafari/AgentShield/tree/main/src/agentshield/mcp), where it shares one proof format and test suite with the other controls. Install with `pip install -e .` from AgentShield and import `agentshield.mcp`. This copy is kept read-only for history.

[![CI](https://github.com/HoZafari/MCP-Guardian/actions/workflows/ci.yml/badge.svg)](https://github.com/HoZafari/MCP-Guardian/actions/workflows/ci.yml)

**Part of the [five-project agent security portfolio](https://github.com/HoZafari/AgentShield/blob/main/docs/PORTFOLIO.md).**

**Security scanner and policy gate for Model Context Protocol (MCP) tool ecosystems.** MCP Guardian inspects tool manifests, tool descriptions, JSON Schema input contracts, server identity metadata, artifact digests, and remote server endpoints.

> Status: research-grade security reference implementation. The current release provides deterministic manifest and endpoint analysis. It is not a full MCP protocol proxy, runtime sandbox, or cryptographic publisher-verification service.

## Capabilities

- Tool manifest consistency and server identity checks.
- Tool-poisoning indicators in descriptions (instruction override and secret exfiltration language).
- JSON Schema hygiene checks for broad/unbounded input types.
- Supply-chain metadata checks for publisher identity and artifact digest.
- Risk scoring with allow/review/block outcomes.
- HTTPS-only endpoint validation.
- SSRF protections against localhost, cloud metadata hostnames, and non-public IP destinations.
- Explicit DNS rebinding/TOCTOU caveat: callers must pin and revalidate the resolved address at connection time.

## Approved manifest integrity

Pin a reviewed tool definition using a digest held outside the MCP server. Any change in description, schema, version or publisher requires review. See [manifest integrity](docs/MANIFEST_INTEGRITY.md) and [action proof integration](docs/proof-carrying-actions-integration.md).

## Architecture

```mermaid
flowchart TD
  A[MCP Registry / Config] --> B[Manifest Normalizer]
  B --> C[Identity & Provenance Checks]
  B --> D[Tool Description / Schema Scanner]
  E[Server Endpoint] --> F[HTTPS + DNS / SSRF Validation]
  C --> G[Risk Aggregator]
  D --> G
  F --> G
  G --> H{Policy Decision}
  H -->|allow| I[Approved MCP Catalogue]
  H -->|review| J[Security Review Queue]
  H -->|block| K[Quarantine]
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
```

## Example

```python
from mcp_guardian.models import ToolDefinition
from mcp_guardian.scanner import ToolManifestScanner

tool = ToolDefinition(
    name="search", description="Search approved internal knowledge",
    input_schema={"type": "object", "properties": {"query": {"type": "string", "maxLength": 200}}},
    server_id="support-mcp", version="1.2.0", publisher="Example Corp", digest="sha256:...",
)
score, decision, findings = ToolManifestScanner().report("support-mcp", [tool])
print(decision, score, findings)
```

## Security limitations

- Description scanning is heuristic and cannot prove that a tool is safe or malicious.
- A declared digest is not verified unless the artifact is independently downloaded and hashed against a trusted source.
- Publisher strings are metadata, not cryptographic identity.
- Endpoint DNS checks can be vulnerable to DNS rebinding unless the resolved address is pinned and checked again at connection time.
- The scanner does not execute tools. Runtime isolation, egress controls, credential brokering, and per-invocation authorization belong in the MCP host/proxy.

## Repository map

- `src/mcp_guardian/`: manifest scanner, endpoint validation, domain models.
- `tests/`: adversarial manifest and SSRF regression tests.
- `docs/THREAT_MODEL.md`: trust boundaries and residual risks.

## Licence

Apache License 2.0. See `LICENSE`.
