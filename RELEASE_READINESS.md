# Release readiness — v1.1.0

Verdict: NOT READY. No v1.1.0 tag, release artifact or publication. G3 design readiness is open; G5 independent verification and G6 release readiness are NOT_RUN. The installed package reports `1.1.0-dev`.

Blocking work: real Linux/macOS runs; host activation smoke for claimed adapters; process-interruption and filesystem-race recovery tests; upstream executable provenance and behavior verification at locked revisions; CI result; dependency/security scan; installation artifact checksum; owner selection of PLC license; independent review; traceability closure and final acceptance. Source manifests, licenses and install guides have been audited at the five locked commits. Windows junction refusal has been tested, but `graphify --version` is currently broken on this machine. The configured CI workflow and local Windows suite do not close these gates.

Do not push, tag or publish based on this snapshot. See [HANDOFF.md](HANDOFF.md) for the next work sequence.
