# Hỏi số liệu công ty bằng AI

Làm một lần, khoảng 20 phút. Sau đó chỉ cần mở lên và hỏi bằng tiếng Việt.

**Cần có trước:** địa chỉ máy chủ `<ĐỊA CHỈ MÁY CHỦ>`, tài khoản và mật khẩu kho. Ba thứ này được đưa trực tiếp cho bạn.

## Cài trên Windows

**1. Tailscale**, đường riêng để vào máy chủ.
- Mở thư mời trong email, bấm nhận lời mời.
- Tải ở `https://tailscale.com/download`, cài xong đăng nhập bằng đúng email được mời.
- Hiện **Select a tailnet** (chọn mạng): chọn mạng của công ty, **không** chọn dòng trùng email của bạn. Tên mạng do người quản trị cho biết.
- Hiện **User approval required**: nhắn người quản trị duyệt, rồi chờ.
- Biểu tượng ở góc dưới bên phải báo Connected là xong.

**2. Python.** Tải ở `https://www.python.org/downloads/`, cài theo mặc định. Rồi bấm nút Start, gõ `PowerShell`, mở lên và dán:
```powershell
py -m pip install "psycopg[binary]"
```

**3. Claude Code.** Cài theo `https://code.claude.com/docs`, đăng nhập bằng tài khoản AI của công ty.

**4. Tải thư mục hỏi kho.** Dán vào PowerShell:
```powershell
cd $HOME
Invoke-WebRequest https://github.com/hoangtra02092006-ui/hoi-kho/archive/refs/heads/main.zip -OutFile hoi_kho.zip
Expand-Archive hoi_kho.zip .
Rename-Item hoi-kho-main hoi_kho
cd hoi_kho
notepad CLAUDE.md
```
Notepad mở ra thì thay các chỗ trong dấu `< >` bằng tên và công việc của bạn, lưu lại rồi đóng. Đừng chuyển thư mục này vào Documents hay Desktop: hai chỗ đó thường tự đồng bộ lên OneDrive, kéo theo cả kết quả có số liệu công ty.

**5. Nhập tài khoản kho.** Vẫn trong cửa sổ đó:
```powershell
py hoi_kho.py cai
```
Nhập địa chỉ máy chủ, tài khoản, mật khẩu. Lúc gõ mật khẩu không hiện chữ. Hiện dòng bắt đầu bằng `ĐẠT` là xong.

## Cài trên Mac
Làm như trên, khác ba chỗ: mở ứng dụng Terminal thay cho PowerShell; gõ `python3` thay cho `py`; ở bước 4 thì mở `https://github.com/hoangtra02092006-ui/hoi-kho`, bấm **Code → Download ZIP**, giải nén, đổi tên thư mục thành `hoi_kho` và để trong thư mục người dùng, rồi gõ `cd ~/hoi_kho`.

## Hằng ngày
1. Tailscale đang bật.
2. Mở PowerShell, vào thư mục và mở Claude Code:
   ```powershell
   cd "$HOME\hoi_kho"
   claude
   ```
3. Hỏi, ví dụ: "Dữ liệu cập nhật tới lúc nào?", "Doanh thu tháng 11/2026 là bao nhiêu?"

Claude sẽ xin phép khi chạy lệnh `hoi_kho.py`. Lệnh này chỉ đọc, không sửa hay xoá được gì trong kho.

## Cần nhớ
- Số liệu cập nhật từ Lark khoảng 30 phút một lần.
- AI nói "định nghĩa chưa được duyệt" thì dùng số đó để tham khảo.
- AI có thể nhầm. Trước khi quyết định theo một con số, hỏi lại: "Số này lấy từ đâu, lọc những gì?"
- Tài khoản của bạn đọc được cả lương và hồ sơ nhân sự. Nội dung AI đọc sẽ gửi tới dịch vụ AI, nên chỉ dùng tài khoản AI của công ty.
- Không cho người khác mượn tài khoản kho. Mất máy hoặc nghi lộ mật khẩu thì báo ngay để khoá.
- Muốn xoá mật khẩu khỏi máy: xoá thư mục `.kho_du_lieu` trong thư mục người dùng của bạn.

## Khi gặp lỗi
| Hiện ra | Cách xử lý |
|---|---|
| Không tới được máy chủ | Bật Tailscale, kiểm tra đúng email; vẫn lỗi thì báo người quản trị kho |
| Sai tài khoản hoặc mật khẩu | Chạy lại `py hoi_kho.py cai` |
| Chưa cài thư viện | Làm lại phần lệnh ở bước 2 |
| `py` không được nhận ra | Cài lại Python ở bước 2, rồi mở cửa sổ PowerShell mới |
| Quá 2 phút nên bị ngắt | Hỏi hẹp lại, ví dụ một tháng thay vì cả năm |
