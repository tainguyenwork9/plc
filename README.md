# Project Lifecycle (PLC)

Phiên bản phát hành gần nhất: v1.0.0. Bản v1.1.0 trong workspace đang phát triển, chưa đạt release gate. Xem [CHANGELOG.md](CHANGELOG.md), [docs/QUICKSTART.md](docs/QUICKSTART.md), [docs/INSTALLATION.md](docs/INSTALLATION.md) và [HANDOFF.md](HANDOFF.md) để biết trạng thái thực tế. English: [README.en.md](README.en.md).
Bộ skill điều phối phát triển phần mềm bằng AI, độc lập công nghệ. Ngôn ngữ tài liệu mặc định: tiếng Việt; định danh, code, API giữ theo dự án.

## Bắt đầu trên Windows / PowerShell
1. Giải nén. Cài các upstream theo `skills/project-lifecycle/references/integrations.md`, kiểm tra phiên bản và quyền hook. PLC không tự tải hoặc chạy mã từ mạng.
2. Đặt thư mục **project-lifecycle** (nguyên thư mục, bao gồm references, templates, scripts) vào thư mục skill của host. Claude Code: `.claude/skills/` trong repo hoặc `$HOME/.claude/skills/` toàn cục. Codex: `.agents/skills/` trong repo hoặc `$HOME/.agents/skills/`. Antigravity App/CLI/IDE: tài liệu hiện hành chỉ rõ project `.agents/skills/` và user `$HOME/.gemini/config/skills/`; PLC chưa có alias installer hoặc smoke riêng. OpenCode và GitHub Copilot cũng tài liệu hóa project `.agents/skills/`, nhưng PLC chưa kiểm chứng activation. Xem [compatibility matrix](docs/audit/COMPATIBILITY_MATRIX.md). Không ghi đè skill trùng tên.
3. Ví dụ cài global Claude Code, chạy từ thư mục vừa giải nén:
   ```powershell
   $dest = Join-Path $HOME '.claude/skills/project-lifecycle'
   if (Test-Path $dest) { throw 'Skill đã tồn tại; review trước khi thay thế' }
   New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
   Copy-Item -Recurse './skills/project-lifecycle' $dest
   ```
   Với Codex thay `.claude/skills` thành `.agents/skills`. Mở phiên mới tại repo dự án. Claude Code (kể cả môi trường Desktop có Code) khác với chat Claude Desktop thông thường; chat không có quyền terminal/file thì chỉ dùng tài liệu, không tự thực thi.
4. Gọi `/project-lifecycle` (Claude Code) hoặc `$project-lifecycle` (Codex), hoặc nói rõ tên skill nếu host không có slash command. Ví dụ: `Dùng project-lifecycle, mode init, profile Standard. Ý tưởng: ... Chỉ phân tích và tạo đặc tả, không code.`
5. Sau khi agent đọc nội dung, phê duyệt khởi tạo tài liệu. Có thể dùng script tùy chọn:
   ```powershell
   python <đường-dẫn-skill>/scripts/plc.py init --root . --profile standard
   python <đường-dẫn-skill>/scripts/plc.py check --root .
   ```
   Script không cài upstream, không tự sửa file đã tồn tại, không commit, không chạy test sản phẩm. Check chỉ kiểm tra cấu trúc/trạng thái/manifest, không phải nghiệm thu.

## Cách sử dụng
- `init`: dự án mới, tạo bộ khung tối thiểu; `adopt`: dự án đang có code, khảo sát trước, không viết lại.
- `spec`: đặc tả feature; `plan`: thiết kế và kế hoạch; `build`: triển khai task đã duyệt; `audit`: kiểm tra độc lập, mặc định chỉ đọc.
- `fix`: lỗi; `release`: kiểm tra phát hành, không publish nếu chưa duyệt; `handoff` / `resume`: bàn giao và tiếp tục; `status`: đọc tiến độ.
- `design`: UX/UI; `change`: thay đổi yêu cầu; `maintain`: bảo trì và cải tiến.
Đây là mode của skill, không phải slash command riêng. Có thể dùng ngôn ngữ tự nhiên.

## Ba profile
Lite: thử nghiệm nhỏ, tài liệu gọn; Standard: mặc định, đặc tả feature và kiểm thử; Production: sản phẩm có người dùng thật, dữ liệu quan trọng, hoặc phát hành thương mại. Nâng mức kiểm soát theo rủi ro, không theo số dòng code. Cả ba không được bỏ qua an toàn, kiểm thử bắt buộc và khai báo giới hạn.

## Nội dung
- SKILL.md: router duy nhất của PLC; references: playbook theo giai đoạn, chỉ đọc phần cần thiết.
- templates: mẫu tài liệu có placeholder, không phải tài liệu đã phê duyệt.
- scripts: scaffold và structural check, Python 3.11+, không dependency ngoài chuẩn.
- examples: prompt mẫu; tests: test script độc lập.
- THIRD_PARTY.md: nguồn gốc, phạm vi tích hợp, credit.

## Kiểm thử bộ skill
Từ thư mục gói: `python -m unittest discover -s tests -v`. Xem `VALIDATION.md`.
PLC v1.0.0 là skill hướng dẫn có script hỗ trợ, không phải runtime multi-agent, plugin marketplace hay workflow engine đã tích hợp tự động. Upstream cài riêng, phải kiểm tra khả năng thực thi theo host và pin phiên bản đã review. Không tuyên bố đã chạy upstream hoặc đã chứng minh hiệu quả thực tế nếu chưa chạy.
