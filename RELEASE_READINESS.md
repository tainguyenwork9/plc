# Release readiness — v1.1.0

Verdict: NOT READY. No v1.1.0 tag, release artifact or publication. G3 design readiness is open; G5 independent verification and G6 release readiness are NOT_RUN. The installed package reports `1.1.0-dev`.

Blocking work: real Linux/macOS runs; host activation smoke for claimed adapters; remaining process-interruption points and filesystem-race recovery tests; upstream executable provenance and behavior verification beyond the isolated Graphify Windows probe; CI result; dependency/security scan; installation artifact checksum; independent review; traceability closure and final acceptance. Source manifests, licenses and install guides have been audited at the five locked commits. Owner chose MIT for PLC and a LICENSE is present. A Graphify install from its locked commit worked in an isolated Windows uv tool directory; the old launcher on PATH still fails. The configured CI workflow and local Windows suite do not close these gates.

Do not push, tag or publish based on this snapshot. See [HANDOFF.md](HANDOFF.md) for the next work sequence.
