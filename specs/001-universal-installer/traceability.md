# F001 traceability — development snapshot

Baseline: `fce1269` plus uncommitted development changes. Evidence: [local test log summary](evidence/README.md). PASS here refers only to listed Windows behavior tests, not feature acceptance across OSes or hosts.

| Requirement / AC | Task | Implementation | Test ID / observed status |
|---|---|---|---|
| FR-001 / AC-001 | T-006 | `install.ps1`, `install.sh`, `uninstall.ps1`, `uninstall.sh` | PowerShell dry-run PASS; Linux/macOS NOT_RUN |
| FR-002 / AC-002 | T-002 | `installer.py:destination` | `test_unknown_host_rejected_without_write` PASS; other hosts NOT_RUN |
| FR-003 / AC-003 | T-003 | `installer.py:install/update/uninstall` | `test_dry_run_does_not_write`, `test_uninstall_dry_run_lists_owned_files_without_removing` PASS on Windows; full dependency listing pending |
| FR-004 / AC-004 | T-002 | `installer.py:install` | `test_conflicting_skill_is_preserved` PASS |
| FR-005 / AC-005 | T-003 | `installer.py:install` | `test_install_repeat_and_uninstall_preserve_other_skill` PASS |
| FR-006 / AC-006 | T-003 | `installer.py:install/update` | `test_update_restores_original_after_install_failure`, `test_interrupted_update_restores_backup_on_next_update`, `test_stale_staging_directory_is_preserved`, `test_install_refuses_interrupted_update_backup` PASS; actual process kill NOT_RUN |
| FR-007 / AC-007 | T-004 | `installer.py:update` | `test_update_keeps_backup_and_uninstall_keeps_backup`, `test_update_refuses_unmanaged_file_without_moving_it` PASS; downgrade test pending |
| FR-008 / AC-008 | T-004 | `installer.py:uninstall` | `test_modified_owned_file_survives_uninstall`, `test_uninstall_refuses_empty_unmanaged_directory_before_deleting`, `test_uninstall_refuses_symlinked_subdirectory` (Windows junction fallback) PASS |
| FR-009 / AC-009 | T-001, T-005 | `upstreams.lock.json`, `diagnostics.py` | `test_integrations_report_five_pinned_sources_without_native_claim` PASS; upstream activation NOT_RUN |
| FR-010 / AC-010 | T-005 | `diagnostics.py:doctor` | `test_doctor_reports_missing_install_and_never_calls_it_verified`, `test_malformed_project_integration_state_has_controlled_error` PASS |
| FR-011 / AC-011 | T-006 | `plc.py:init/check` preserved | Baseline 10 tests PASS on Windows |
| FR-012 / AC-012 | T-006 | `plc.py` preview and explicit `yes` gate | `test_interactive_install_decline_does_not_write`, `test_interactive_install_accepts_explicit_yes` PASS; interactive update/uninstall scenarios pending |
| NFR-001 | T-006/T-007 | Wrappers and core | Source review; no machine-wide policy change; other OS NOT_RUN |
| NFR-002 | T-002/T-007 | `managed_path`, `verify_tree` | Traversal and Windows junction PASS; filesystem race NOT_RUN |
| NFR-003 | T-001/T-007 | No download path in installer | Source review; dependency scan NOT_RUN |
| NFR-004 | T-007 | No credential handling in core | Secret leakage test NOT_RUN |
| NFR-005 | T-008 | Master skill and canonical F001 files | Manual review pending |

Uncovered AC and NFR are not accepted. G5 remains NOT_RUN.
