# MCP Guardian threat model

## Assets

- MCP server and tool identity.
- Tool descriptions and JSON Schema input contracts.
- Tool packages, versions, publisher claims, and integrity digests.
- Credentials and data reachable through downstream tools.
- MCP host network access and local/cloud metadata endpoints.

## Trust boundaries

1. Registry/configuration to scanner: manifests are untrusted input.
2. Publisher metadata to trust decision: strings and self-declared digests are not proof of identity.
3. MCP host to remote server: endpoint resolution and transport establish an SSRF boundary.
4. Agent to tool: tool descriptions are data, never privileged instructions.
5. Tool execution to host resources: requires independent authorization and sandboxing not provided by this scanner.

## Threats and controls

| Threat | Reference control | Residual risk |
|---|---|---|
| Tool poisoning | Heuristic scan of description language | Novel/encoded semantic payloads may evade detection |
| Over-permissive tool input | JSON Schema breadth and length checks | Schema semantics and runtime enforcement need deeper validation |
| Server identity confusion | Server ID consistency checks | Does not authenticate server cryptographically |
| Supply-chain tampering | Missing digest/publisher findings | Does not verify signatures or fetch artifacts |
| SSRF to internal services | HTTPS-only, localhost/metadata/private-address rejection | DNS rebinding/TOCTOU requires connection-time pinning |
| Duplicate or ambiguous tools | Duplicate-name detection | Namespace collision rules depend on host implementation |

## Required production controls

- Cryptographically verify publisher identity and signed artifacts.
- Resolve and pin destination IPs at connection time; revalidate redirects and connection targets.
- Enforce egress allowlists at network layer.
- Run tools in isolated processes/containers with scoped credentials.
- Require per-invocation authorization and argument validation.
- Maintain a signed inventory and continuous drift monitoring.
