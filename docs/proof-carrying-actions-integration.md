# Proof gate integration: MCP Guardian

The MCP proof gate sits immediately before the transport sends a tool call.
It binds the authenticated subject, tenant, MCP audience, server identity,
exact tool name, canonical argument object, policy version and approval to a
single-use proof. A tool name or argument substitution produces a different
input digest and must be denied by the verifier.

The transport must call the gate after schema validation and immediately
before dispatch. It must not allow a separate code path to invoke the MCP
server without this check. Network destination validation, DNS pinning,
TLS hostname validation, server identity verification, and egress policy
remain independent mandatory controls.

Run tests with pytest. The adapter does not itself execute or proxy MCP calls.
