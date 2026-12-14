# Manifest integrity pinning

A trusted administrator reviews a manifest and stores its digest outside the MCP server. Before execution, compare the current snapshot with that trusted pin. The digest covers tool name, description, schema, server identity, version, publisher and declared artifact digest. Any modification requires review. Tool ordering alone does not affect the pin.

Run pytest tests/test_integrity.py. This mechanism detects metadata drift; it does not authenticate a publisher, verify artifact bytes, attest server behaviour or establish transport security. A runtime integration must bind the reviewed snapshot to the actual connection and tool invocation, and prevent mutation after validation.
