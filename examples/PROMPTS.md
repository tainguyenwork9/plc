# Prompt mẫu
## Dự án mới
Dùng project-lifecycle, mode init, Standard. Ý tưởng: [mô tả]. Tạo brief, phân tích scope/MVP, risks, constitution và đề xuất kiến trúc. Hỏi các quyết định quan trọng chưa rõ. Không code, không cài dependency khi chưa duyệt.
## Dự án đang có code
Dùng project-lifecycle adopt, Production. Đọc repo, dùng Graphify với scope an toàn, xác minh source và tài liệu. Ghi baseline, phân biệt hành vi hiện tại với yêu cầu mong muốn, đề xuất spec gap; không rewrite hoặc tự sửa code.
## Feature
Dùng project-lifecycle spec rồi plan cho [feature]. Spec Kit là canonical; Superpowers brainstorming/writing-plans; Ponytail reuse; Graphify impact. Chỉ chuẩn bị G1–G3, dừng ở quyết định cần duyệt.
## Triển khai
Dùng project-lifecycle build cho feature [ID], task [ID]. Chỉ phạm vi đã duyệt, một executor, TDD và fresh evidence. Không tự push hay merge.
## QA agent
Dùng project-lifecycle audit, đọc spec/plan/tasks/source/test, kiểm thử độc lập trong môi trường an toàn, Graphify và Ponytail; Unslop nếu có UI. Product code read-only. Báo cáo lỗi path:line, reproduction, exit code, log, blockers. Không chấp nhận báo cáo developer thay kiểm thử.
## UI
Dùng project-lifecycle design, audit-only trước. Unslop đánh giá [screen], kèm UX, accessibility và business flow. Đề xuất thay đổi, không chỉnh UI trước khi được phép.
## Bàn giao
Dùng project-lifecycle handoff, cập nhật status/handoff dựa vào git và evidence thật. Agent mới gọi resume, kiểm tra baseline và tiếp tục task đầu tiên chưa hoàn thành.
## Release
Dùng project-lifecycle release, Production. Kiểm tra đúng commit/artifact, installer/deploy, upgrade, license, bảo mật, performance, rollback. Không publish. Nếu môi trường thiếu, ghi BLOCKED và checklist còn thiếu.
