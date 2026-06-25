# Convert_md — Siêu Tốc Chuyển Đổi Tài Liệu Sang Markdown Cho AI (Claude, Gemini, ChatGPT)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Chrome Web Store](https://img.shields.io/badge/Chrome_Extension-Convert__md-blue.svg)](https://github.com/MinhHK68/Convert_md)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-brightgreen.svg)](#)

**Convert_md** là một Chrome Extension mạnh mẽ giúp tối ưu hóa cách làm việc của bạn với các AI Chat (Claude, Gemini, ChatGPT). Thay vì tải lên các file PDF hay Word cồng kềnh làm tiêu tốn lượng lớn **Token**, Convert_md chuyển đổi tức thì các tệp tài liệu của bạn sang định dạng **Markdown tối giản** cục bộ hoặc qua đám mây, sau đó tự động đính kèm (auto-upload) hoặc dán trực tiếp vào ô chat chỉ với **một cú kéo thả**.

<div align="center">
  <img src="assets/main_ui.png" alt="Giao diện chính của Convert_md" width="45%" style="margin-right: 5%;" />
  <img src="assets/settings_ui.png" alt="Cài đặt Convert_md" width="45%" />
</div>

---

## ⚡ Tại sao bạn nên sử dụng Convert_md?

*   **📉 Tiết kiệm đến 70% Token:** Các mô hình AI đọc tài liệu thô (nhất là PDF, Word) cực kỳ tốn token do chứa nhiều siêu dữ liệu định dạng ẩn. Định dạng Markdown giúp giữ nguyên cấu trúc tiêu đề, bảng biểu, danh sách mà không có dữ liệu thừa, giúp AI phản hồi nhanh hơn và tiết kiệm dung lượng ngữ cảnh (Context Window).
*   **🚀 Trải nghiệm Kéo-Thả (Zero-Click) Tuyệt Đối:** Chỉ cần thả file tài liệu vào popup, hệ thống tự động xử lý và đẩy thẳng dữ liệu vào ô chat của AI tab hiện tại.
*   **🤖 Tự Động Upload (Auto-Attach File):** Hỗ trợ đính kèm tệp `.md` tạm thời tự động trên cả Gemini và Claude (qua công cụ Native Automation) giúp bạn không cần bấm chọn tệp thủ công.
*   **🔒 Bảo Mật Cục Bộ (Local Mode):** Với tính năng Local/Native, mọi hoạt động chuyển đổi tệp đều diễn ra offline trên máy tính của bạn thông qua Python host. Không có dữ liệu nào rời khỏi thiết bị của bạn.
*   **🌐 Chế Độ Đám Mây Siêu Việt (Cloud Mode):** Tích hợp Mathpix API hỗ trợ chuyển đổi các file PDF chứa công thức Toán học phức tạp và Bảng biểu chi tiết thành Markdown dạng bảng/LaTeX chuẩn xác nhất.

---

## 🛠️ Hỗ Trợ Đa Dạng Định Dạng

| Định dạng file | Cloud Mode (Mathpix OCR) | Local Mode (Không cần mạng) |
| :--- | :---: | :---: |
| **PDF** | ✅ Trích xuất Công thức, Bảng biểu | ⚡ Trích xuất text cơ bản |
| **Word (.docx)** | ✅ Hỗ trợ đầy đủ | ✅ Hỗ trợ đầy đủ |
| **Excel (.xlsx)** | ✅ Chuyển đổi bảng Markdown | ✅ Chuyển đổi bảng Markdown |
| **Powerpoint (.pptx)** | ✅ Trích xuất toàn bộ slide | ✅ Trích xuất toàn bộ slide |
| **TXT / MD** | ✅ Xử lý local siêu tốc | ✅ Xử lý local siêu tốc |
| **CSV** | ✅ Chuyển thành bảng MD | ✅ Chuyển thành bảng MD |
| **HTML / RTF** | ✅ Làm sạch mã, xuất MD | ✅ Làm sạch mã, xuất MD |

---

## 💡 Đèn LED Trạng Thái Trực Quan

Nhìn lướt qua icon extension hoặc góc phải popup để biết hệ thống đang làm gì:
*   🔘 **Xám (Idle):** Đang chờ file.
*   🟢 **Xanh lá (Ready - nhấp nháy):** Đã kết nối với bộ chuyển đổi, sẵn sàng xử lý.
*   🟡 **Vàng (Busy - chớp nhanh):** Đang đọc file, chuyển đổi hoặc đang thực hiện gửi tự động lên AI.
*   🔴 **Đỏ (Error):** Có lỗi xảy ra (thiếu API key hoặc chưa khởi chạy Local Host).

---

## 📦 Hướng Dẫn Cài Đặt Chi Tiết (Step-by-Step)

### Bước 1: Cài đặt Extension lên Trình duyệt (Chrome / Brave / Edge)
1. Tải thư mục `doc2md-extension-dist` về máy tính.
2. Mở trình duyệt Chrome, truy cập địa chỉ: `chrome://extensions`
3. Bật **Developer mode** (Chế độ nhà phát triển) ở góc trên bên phải.
4. Chọn **Load unpacked** (Tải tiện ích đã giải nén).
5. Trỏ tới thư mục `doc2md-extension-dist` vừa tải về.

---

### Bước 2: Cài đặt Local Native Host (Bắt buộc nếu chạy Offline / Local Mode)

#### 🔹 Trên Windows:
1. Đảm bảo máy tính của bạn đã cài đặt **Python 3** (Tải từ [python.org](https://www.python.org/downloads/)).
2. Nhấp đúp vào file `install-windows.bat` trong thư mục extension.
3. Khi cửa sổ hiển thị yêu cầu nhập **Extension ID**, hãy copy mã ID của Convert_md trên trang `chrome://extensions` (ví dụ: `gkbicd...`), dán vào và nhấn **Enter**.
4. Script sẽ tự động tải các thư viện cần thiết (`markitdown`, `pyautogui`, `pyperclip`), cài đặt registry và cấu hình liên kết.

#### 🔹 Trên macOS / Linux:
Mở Terminal, truy cập vào thư mục `native-host` và chạy:
```bash
chmod +x install.sh
./install.sh
```
Sau đó nhập **Extension ID** khi được yêu cầu.

---

### Bước 3: Cấu Hình và Sử Dụng

1. Bấm vào biểu tượng mảnh ghép trên Chrome, ghim tiện ích **Convert_md** lên thanh công cụ.
2. Bấm vào icon **Convert_md** để mở giao diện:
   * **API Đám mây (Cloud API):** Thích hợp khi xử lý file PDF chứa toán học/đồ thị. Nhấp vào bánh răng cài đặt ⚙️, dán API key Mathpix dạng `app_id:app_key` để dùng.
   * **Cục bộ / Native (Local):** Chọn phần này nếu bạn muốn bảo mật offline. Bấm nút **Kiểm tra kết nối** để kiểm tra liên kết với Python Host.
3. Bật tính năng **Tự động chèn vào ô chat (Auto-Inject)** trong cài đặt.
4. Chọn **Phương thức chèn**:
   * **Dán văn bản:** Dán thẳng nội dung Markdown vào ô nhập liệu AI (Thích hợp cho văn bản ngắn, ghi chú).
   * **Đính kèm tệp:** Tự động tạo tệp `.md` tạm thời và đính kèm vào phần file tải lên của Claude/Gemini (Khuyên dùng cho văn bản dài, giúp tránh lag trình duyệt).
5. Mở tab Claude hoặc Gemini, mở popup Convert_md lên và kéo thả file tài liệu của bạn vào vùng nét đứt.
6. **Tận hưởng thành quả!** Mã nguồn làm rối siêu nhẹ giúp extension chạy mượt mà, tự động điền và tải lên chỉ trong tích tắc.

---

## 🔒 Cam Kết Quyền Riêng Tư

*   **Local Mode:** Dữ liệu tài liệu của bạn không bao giờ rời khỏi máy tính. Toàn bộ quá trình chuyển đổi thực hiện offline trên bộ cài Python local của bạn.
*   **Cloud Mode:** Chỉ khi bạn chuyển sang Cloud API, file mới được gửi lên API Mathpix bảo mật để phân tích cấu trúc chữ viết/toán học.
*   **Mã nguồn mở an toàn:** Không thu thập cookie, lịch sử duyệt web hay bất kỳ thông tin nhạy cảm nào.

---

## 📄 Giấy phép

Mã nguồn được phân phối dưới giấy phép MIT License. Bạn hoàn toàn có thể sử dụng và phát triển thêm cho mục đích cá nhân.
