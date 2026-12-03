# PLC architecture (v1.1 development)

PLC remains one master skill with lazily read playbooks. The Python standard-library CLI scaffolds project state, checks its structure and manages PLC-owned skill files. PowerShell/POSIX wrappers forward arguments. The upstream lock records immutable source revisions and documented installation/verification routes; upstream executables and plugins remain independent. `plc doctor` separates file integrity from agent smoke status.

The target's `.plc-install.json` inventories owned file hashes. Install refuses an unowned name collision. Update preserves the old directory as a sibling backup. Uninstall checks hashes and unowned contents before removing the managed directory. This is a development design; concurrent filesystem mutation, abrupt termination and all host activation paths require further verification before release.
