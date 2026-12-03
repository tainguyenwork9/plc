# Governance / Source of truth
## Profile và phạm vi
Lite: project brief + spec gọn (có thể gộp plan/tasks nếu không dùng native Spec Kit), test thực tế, handoff. Standard: constitution, brief, architecture, spec/plan/tasks riêng, traceability, test evidence, review. Production: Standard + threat model, NFR định lượng, migration/rollback, UAT/acceptance, security/dependency/license audit, môi trường sạch, independent review, release owner approval. Tăng kiểm soát theo tác động; không bỏ qua kiểm tra bắt buộc vì profile Lite. Đề xuất profile, ghi lý do; chủ dự án xác nhận khi có chi phí hoặc ảnh hưởng lớn.

## Vòng đời và gate
| Gate | Điều kiện | Chứng cứ / người duyệt |
|---|---|---|
| G0 Discovery | Vấn đề, đối tượng, phạm vi, mục tiêu, feasibility, unknowns | Brief + quyết định go/no-go; owner |
| G1 Requirements | Constitution, yêu cầu định danh, acceptance đo được, critical unknowns resolved | Spec/brief; owner + reviewer nếu có |
| G2 Design | Kiến trúc, contracts, NFR, risk, phương án tối giản, UI nếu applicable | ADR/design; owner duyệt tradeoff |
| G3 Ready | Task map tới spec, dependencies, test plan, baseline, không có conflict nghiêm trọng | Audit spec/plan/tasks; reviewer |
| G4 Implemented | Task thực hiện đúng phạm vi, test trực tiếp, không thay đổi yêu cầu ngầm | Diff, test log; developer |
| G5 Verified | Acceptance + regression, traceability đầy đủ, không có blocker | Reviewer độc lập, evidence đúng commit |
| G6 Release ready | Build, security/license, install/deploy, migration/rollback, UAT theo rủi ro | Release report; owner approval |
| G7 Released | Artifact đúng version/commit/checksum; xác minh sau deploy | Release receipt, smoke; authorized operator |
| G8 Maintenance | Theo dõi incident, change, debt, update docs | Incident/CR + evidence; lặp G1–G7 nếu cần |
Không giả định mọi dự án là waterfall: G1–G5 lặp theo feature; có thể thiết kế nhiều feature song song nếu contracts ổn định. Gate failed -> quay về bước gây lỗi; mở lại gate chịu ảnh hưởng nếu baseline thay đổi. G7 không được chạy nếu chưa có quyền publish.

## Tài liệu chính
`.specify/memory/constitution.md` (native Spec Kit); `docs/project-brief.md`, `docs/architecture.md`, `docs/ux.md` (khi có UI), `docs/adr/`, `docs/traceability.md` (view/index), `docs/risks.md`, `docs/test-strategy.md`, `docs/release/`, `.plc/state.json`, `.plc/STATUS.md`, `.plc/HANDOFF.md`, `.plc/integrations.json`. Feature paths do phiên bản Spec Kit thực tế cung cấp, thường `specs/<feature>/spec.md`, `plan.md`, `tasks.md`; native artifacts được ưu tiên, mẫu PLC chỉ fallback hoặc bổ sung section. `implementation-notes.md` chỉ tham chiếu task IDs đã có. Đừng tạo SRS/BRD/PRD trùng thông tin; project brief là tổng quan, behavior nằm ở feature spec. ADR là canonical cho quyết định kỹ thuật. Traceability tổng hợp link, không sao chép acceptance text.

## Trạng thái và ID
Project state: `draft`, `active`, `blocked`, `released`, `maintenance`. Feature: `draft -> approved -> ready -> in_progress -> implemented -> verified -> released`; `blocked` có lý do và resume state; regression/CR có thể đưa về bước thích hợp, lưu lịch sử. Gate: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NA`. `NA` có lý do; không dùng NA để bỏ yêu cầu bắt buộc. `PASS` phải có evidence path, commit, reviewer; với tài liệu trước code có thể dùng commit tài liệu; chưa có commit -> ghi snapshot trong report và không gắn PASS vào state cho đến baseline có commit. Mẫu state script cố ý không tự chuyển trạng thái.
ID: `F001-FR-001`, `F001-AC-001`, `F001-T-001`, `F001-TC-001`, `F001-EV-001`; `NFR-001` cho global; `ADR-001`, `CR-001`, `BUG-001`. Nếu native tasks dùng T001, giữ nguyên ID và namespace feature trong traceability. Không renumber ID đã tham chiếu. Ví dụ `F001-FR-001 -> F001-AC-001 -> F001:T001 -> F001-TC-001 -> F001-EV-001`.

## Vai trò và phê duyệt
Owner quyết định scope, behavior, significant tradeoff, irreversible operation và release. Planner soạn đặc tả/plan; developer triển khai; reviewer đọc spec/source/diff và chạy test độc lập, không sửa product code trong audit mặc định; operator phát hành khi authorized. Một người có thể giữ nhiều vai trò nhưng phải ghi thiếu độc lập. Agent session mới không mặc nhiên là independent reviewer nếu chỉ đọc báo cáo của developer. Không gán danh tính/phê duyệt giả.
Phê duyệt ghi quyết định, người có quyền, thời điểm, phạm vi, baseline. Approval cho nhóm task ít rủi ro có thể gom lại, không bắt người dùng duyệt từng dòng. Thay đổi schema breaking, quyền truy cập, dependency có rủi ro, destructive operation, chi phí hoặc publish phải xin quyền đúng phạm vi. Không tự vượt sandbox/hook.

## Bằng chứng
Ghi command nguyên văn (redact secret), cwd, toolchain, commit hoặc fingerprint dirty diff, timestamp, exit code, log/artifact path, kết quả expected/actual, test fail/skip/block, env, reviewer. Chỉ dùng bằng chứng liên quan baseline. Test fixture/mock không chứng minh tích hợp thật. Không đưa secret, token, dữ liệu khách hàng vào log; lưu log đã lọc, dùng artifact store nếu lớn. Với Production lưu checksum release, kiểm tra lại trên máy/môi trường sạch. Mẫu `evidence.md`, `traceability.md`, `gate-report.md`.
