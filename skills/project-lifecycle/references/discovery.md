# Init / Adopt
**Inputs:** ý tưởng, repo nếu có, đối tượng, constraints, quyền truy cập. **Outputs:** project brief, risk register, constitution, baseline, profile, G0/G1 draft.
1. Xác định mục tiêu người dùng, vấn đề, hiện trạng, tiêu chí thành công đo được, stakeholder, in/out scope, budget/time constraints, assumptions, unknowns. Dùng Superpowers brainstorming; Spec Kit assess optional nếu cài và cần. Không ép lựa chọn stack trước nghiệp vụ.
2. Với greenfield: đánh giá 2–3 lựa chọn (kể cả không build), chọn MVP có giá trị; Ponytail ưu tiên chức năng sẵn có hoặc cách đơn giản. Graphify NA nếu chưa có code/doc đáng kể; không sinh graph rỗng giả.
3. Với brownfield: chỉ đọc Git status, README/AGENTS, manifests, entry points, configs, tests; xem docs và migrations. Dùng Graphify scoped, lần theo luồng chính; xác minh file thật. Tách intended vs observed vs unknown. Không rewrite, không delete, không overwrite docs cũ; chụp baseline test/build chỉ khi có quyền và môi trường an toàn. Ghi lỗi có trước.
4. Xây brief (template), risks, constitution qua native Spec Kit hoặc fallback. Các invariant: spec before new behavior, traceability, test evidence, least privilege, security, no silent changes, no fabricated reports, review theo rủi ro. Không đưa rule công nghệ không cần thiết vào constitution.
5. Chủ dự án duyệt MVP/scope và các rủi ro có ảnh hưởng; có thể dừng với no-go. Cập nhật state và handoff. Chỉ sinh docs cần dùng tiếp, không tạo hàng chục file trống.
**Gate:** G0/G1 theo governance; nếu chưa có approval ghi draft, không code feature mới.
