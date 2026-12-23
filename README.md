<a href="https://minhduckx2004.github.io/"><img src="hinh/dau-trang.svg" width="100%" alt="Nguyễn Minh Đức, DevOps/AI Monitoring"></a>

Tôi làm DevOps và giám sát hệ thống AI: biết sớm khi có sự cố, và để agent tìm ra chỗ hỏng. Bạn tự gây sự cố thử được ở **[minhduckx2004.github.io](https://minhduckx2004.github.io/)**, có cả video demo.

### Repo chính

| | |
|---|---|
| [Real2Sim Studio](https://github.com/minhduckx2004/Real2Sim_DATN_20224954) | Từ video nhà kho thành cảnh 3D cho robot. Dự án nhóm, phần của tôi là TwinHouse |
| [VeKyThuat2Sim](https://github.com/minhduckx2004/VeKyThuat2Sim) | Bản vẽ kỹ thuật 2D thành mô hình 3D chính xác, tự đối chiếu và cảnh báo chỗ sai |
| [MAPHub](https://github.com/minhduckx2004/MD-Map) | Bộ cài phần mềm soạn đề Toán cho giáo viên |
| [hocTiengAnh](https://github.com/minhduckx2004/hocTiengAnh) | Sổ từ vựng Anh, Trung: AI điền nghĩa, ôn bằng thẻ lặp lại ngắt quãng |
| [MacWin](https://github.com/minhduckx2004/MacWin) | Giao diện kiểu macOS cho Windows, viết bằng Rust |
| [TroLy](https://github.com/minhduckx2004/TroLy) | Ô chat trên màn hình nền: mở ứng dụng, tìm file, nhắc việc |
| [detoan-ocr](https://github.com/minhduckx2004/detoan-ocr) | PDF đề Toán thành ngân hàng câu hỏi có đáp án |
| [fusetrack](https://github.com/minhduckx2004/fusetrack) | Theo dõi xe bằng LiDAR và camera, tự sửa góc lắp lệch |

<br>

<a href="https://minhduckx2004.github.io/#sentinel"><img src="hinh/sentinel.svg" width="100%" alt="Sentinel"></a>

Hệ thống giám sát có đội agent AI trực cùng, dựng trong lab với dữ liệu thanh toán giả.

- Cảnh báo theo ngân sách lỗi (SLO) và theo log bất thường
- Prometheus, Loki, Tempo, Grafana chạy trên Kubernetes hoặc Docker Compose
- Đội agent đọc log, số đo, trace, lịch sử triển khai rồi xếp hạng nguyên nhân
- Cổng MCP chỉ cho đọc, che dữ liệu cá nhân, giới hạn chi phí từng sự cố
- Tin nhắn Teams cho người trực, kèm bằng chứng và bước xử lý
- 14 kịch bản diễn tập sự cố bấm nút

<a href="https://minhduckx2004.github.io/#llm"><img src="hinh/giam-sat-llm.svg" width="100%" alt="Giám sát LLM"></a>

Theo dõi một chatbot để biết nó chậm, tốn hay sai ở bước nào.

- Trace từng bước trên Langfuse: tìm tài liệu, sinh chữ, token, chi phí
- Log có cấu trúc, đã xoá dữ liệu cá nhân, mỗi yêu cầu một mã theo dõi
- SLO cho độ trễ và bảng theo dõi sáu ô
- Đổi hoặc lùi phiên bản prompt không cần sửa mã

<a href="https://minhduckx2004.github.io/#im-lang"><img src="hinh/loi-im-lang.svg" width="100%" alt="Lỗi im lặng"></a>

Tôi cố ý làm hỏng dữ liệu, thước đo và cảm biến để xem bộ kiểm có nhận ra không.

- Bộ kiểm dữ liệu cho RAG, bắt được mất bản ghi, ghép nhầm và tóm tắt bị cắt
- Kiểm thước đo chất lượng câu trả lời, tìm ra thước đo nào bị câu sai qua mặt
- [fusetrack](https://github.com/minhduckx2004/fusetrack): tự phát hiện và sửa camera lắp lệch góc

<a href="https://minhduckx2004.github.io/#maphub"><img src="hinh/maphub.svg" width="100%" alt="MAPHub"></a>

Phần mềm soạn đề Toán cho giáo viên trên Windows, tôi tự làm từ giao diện đến đóng gói.

- Tách ảnh, PDF, Word thành từng câu hỏi
- Ngân hàng câu hỏi, tạo đề theo ma trận, trộn mã, đề riêng cho từng học sinh
- Xuất Word với công thức MathType sửa được
- Vẽ hình, giải đề, xuất video bài giảng, tự dừng khi chạm ngân sách AI

<a href="https://minhduckx2004.github.io/#twinhouse"><img src="hinh/twinhouse.svg" width="100%" alt="TwinHouse"></a>

Bản sao 3D của nhà kho dựng từ video, để robot tập chạy trước. Đây là phần của tôi trong dự án nhóm Real2Sim Studio.

- Tách vật và tạo vùng va chạm ngay trên laptop Windows, card đồ hoạ 4 GB
- Sửa vùng va chạm trên giao diện, mỗi lần sửa là một phiên bản
- Chặn phát hành khi cảnh còn lỗi, kèm báo cáo đo độ đúng

<br>

**Tôi hay dùng** Kubernetes, Docker, Prometheus, Grafana, Loki, Tempo, Alertmanager, Langfuse, Claude Agent SDK, MCP, Python, FastAPI, TypeScript, Rust.

<sub>In English: DevOps and AI monitoring. SLO alerting, log, metric and trace pipelines, and AI agents that investigate incidents.</sub>
