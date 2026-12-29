# Hỏi số liệu công ty bằng AI

Bạn hỏi bằng tiếng Việt, AI vào kho dữ liệu lấy số rồi trả lời. Cài một lần khoảng 20 phút. AI chỉ đọc, không sửa hay xoá được gì.

Hướng dẫn này dành cho máy Windows. Máy Mac xem ở cuối trang.

## Trước khi bắt đầu
Người quản trị kho sẽ đưa riêng cho bạn 4 thông tin:

| Thông tin | Dùng ở |
|---|---|
| Thư mời Tailscale, gửi vào email của bạn | Bước 1 |
| Tên mạng Tailscale của công ty | Bước 1 |
| Địa chỉ máy chủ | Bước 5 |
| Tài khoản và mật khẩu kho | Bước 5 |

## Cài đặt, chỉ làm một lần

### Bước 1. Tailscale, đường riêng để vào kho
1. Mở thư mời trong email, bấm nhận lời mời, đăng nhập bằng chính email đó.
2. Hiện **User approval required** thì nhắn người quản trị duyệt, rồi chờ.
3. Tải Tailscale ở https://tailscale.com/download, cài đặt và đăng nhập bằng email đó.
4. Hiện **Select a tailnet** thì chọn **tên mạng của công ty**, đừng chọn dòng trùng email của bạn. Bấm **Connect**.

✅ Xong khi biểu tượng Tailscale ở góc dưới bên phải màn hình báo **Connected**.

### Bước 2. Python
Tải ở https://www.python.org/downloads/, mở file vừa tải và cài theo mặc định.

### Bước 3. Claude Code, phần mềm AI
1. Bấm nút Start, gõ `PowerShell`, mở **Windows PowerShell**. Các bước sau đều dán lệnh vào cửa sổ này rồi nhấn Enter.
2. Dán:
   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```
3. Cài xong thì **đóng cửa sổ, mở lại PowerShell**, gõ `claude` và đăng nhập bằng tài khoản AI của công ty.
4. Đăng nhập xong gõ `/exit` để thoát.

### Bước 4. Tải bộ hỏi kho
Dán cả đoạn:
```powershell
cd $HOME
Invoke-WebRequest https://github.com/hoangtra02092006-ui/hoi-kho/archive/refs/heads/main.zip -OutFile hoi_kho.zip
Expand-Archive hoi_kho.zip .
Rename-Item hoi-kho-main hoi_kho
cd hoi_kho
py -m pip install "psycopg[binary]"
notepad CLAUDE.md
```
Notepad mở ra: thay các chỗ trong dấu `< >` bằng tên và công việc của bạn, bấm Ctrl+S để lưu rồi đóng lại.

### Bước 5. Nhập tài khoản kho
```powershell
py hoi_kho.py cai
```
Nhập lần lượt địa chỉ máy chủ, tài khoản, mật khẩu. Lúc gõ mật khẩu màn hình không hiện gì, cứ gõ hết rồi nhấn Enter.

✅ Xong khi hiện dòng bắt đầu bằng **ĐẠT**.

## Dùng hằng ngày
1. Kiểm tra Tailscale đang **Connected**.
2. Mở PowerShell, dán:
   ```powershell
   cd $HOME\hoi_kho
   claude
   ```
3. Hỏi bằng tiếng Việt, ví dụ:
   - Dữ liệu cập nhật tới lúc nào?
   - Doanh thu tháng 11/2026 là bao nhiêu?
   - Khách đang nợ công ty tổng cộng bao nhiêu?

Lần đầu, Claude hỏi có tin thư mục này không, và xin phép chạy `hoi_kho.py`: bấm đồng ý. Dùng xong gõ `/exit`.

## Cần nhớ
- **AI có thể nhầm.** Trước khi quyết định theo một con số, hỏi lại: "Số này lấy từ đâu, lọc những gì?"
- AI nói "định nghĩa chưa được duyệt" thì chỉ dùng số đó để tham khảo.
- Số liệu tự cập nhật khoảng 30 phút một lần.
- **Chỉ dùng tài khoản AI của công ty**, vì những gì AI đọc sẽ được gửi tới dịch vụ AI, kể cả thông tin nhân sự.
- Không cho người khác mượn tài khoản kho. Mất máy hoặc nghi lộ mật khẩu thì báo người quản trị ngay.
- Để nguyên thư mục `hoi_kho` ở chỗ cũ. Chuyển vào Documents hay Desktop thì số liệu có thể tự lên OneDrive.

## Khi gặp lỗi
| Hiện ra | Cách xử lý |
|---|---|
| Không tới được máy chủ | Bật Tailscale, xem có đúng email và đúng mạng công ty không |
| Sai tài khoản hoặc mật khẩu | Làm lại bước 5 |
| Chưa cài thư viện | Dán `py -m pip install "psycopg[binary]"` |
| `py` is not recognized | Làm lại bước 2, rồi mở PowerShell mới |
| `claude` is not recognized | Đóng PowerShell, mở lại; vẫn lỗi thì làm lại bước 3 |
| Quá 2 phút nên bị ngắt | Hỏi hẹp lại, ví dụ một tháng thay vì cả năm |

Vẫn không được thì chụp màn hình gửi người quản trị. **Đừng chụp hay gửi mật khẩu.**

Không dùng nữa: xoá hai thư mục `hoi_kho` và `.kho_du_lieu` trong thư mục người dùng của bạn. Mật khẩu nằm ở thư mục thứ hai.

## Máy Mac
Bước 1 và 2 làm như trên. Mở ứng dụng **Terminal** thay cho PowerShell, rồi:
- **Bước 3:** `curl -fsSL https://claude.ai/install.sh | bash`
- **Bước 4:** dán cả đoạn, rồi điền tên và công việc vào cửa sổ hiện ra:
  ```bash
  cd ~
  curl -L https://github.com/hoangtra02092006-ui/hoi-kho/archive/refs/heads/main.zip -o hoi_kho.zip
  unzip hoi_kho.zip && mv hoi-kho-main hoi_kho && cd hoi_kho
  python3 -m pip install "psycopg[binary]"
  open -e CLAUDE.md
  ```
- **Bước 5:** `python3 hoi_kho.py cai`
- **Hằng ngày:** `cd ~/hoi_kho && claude`
