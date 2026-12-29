# Nối harness của bạn vào kho dữ liệu công ty

Thêm một thư mục `kho-du-lieu` vào harness đang dùng. Sau đó hỏi số liệu ngay trong harness đó. Các file sẵn có của bạn **không bị thay đổi**, trừ một mục bạn tự thêm ở bước 3.

| File | Để làm gì |
|---|---|
| `HUONG-DAN-AI.md` | AI đọc: tra định nghĩa ở đâu, lấy số ở đâu, trả lời phải kèm gì |
| `hoi_kho.py` | Kết nối tới kho, chỉ đọc |

## Cần có trước
- **Tailscale** đang Connected, đăng nhập bằng email được mời ([tải ở đây](https://tailscale.com/download)). Hiện *User approval required* thì nhắn người quản trị duyệt. Hiện *Select a tailnet* thì chọn mạng của công ty, đừng chọn dòng trùng email của bạn.
- **Python** ([tải ở đây](https://www.python.org/downloads/)).
- **Địa chỉ máy chủ, tài khoản, mật khẩu kho**: người quản trị đưa riêng.

## Thiết lập, một lần

**Bước 1. Tải vào harness.** Mở PowerShell, vào thư mục harness của bạn (thay đường dẫn ở dòng đầu), rồi dán:
```powershell
cd "C:\đường\dẫn\tới\harness"
Invoke-WebRequest https://github.com/hoangtra02092006-ui/hoi-kho/archive/refs/heads/main.zip -OutFile kho.zip
Expand-Archive kho.zip .
Rename-Item hoi-kho-main kho-du-lieu
Remove-Item kho.zip
py -m pip install "psycopg[binary]"
```

**Bước 2. Cấu hình kết nối.** Vẫn trong cửa sổ đó:
```powershell
py kho-du-lieu/hoi_kho.py cai
```
Nhập địa chỉ máy chủ, tài khoản, mật khẩu (gõ mật khẩu không hiện chữ). Hiện dòng bắt đầu bằng **ĐẠT** là đã nối được.

Thông tin này lưu ở `.kho_du_lieu/cau_hinh.json` trong thư mục người dùng của máy, nằm ngoài harness. Đừng gửi file đó cho ai.

**Bước 3. Báo cho AI biết.** Mở file dặn AI của harness (`CLAUDE.md`, `AGENTS.md` hoặc file tương đương), thêm mục này vào cuối. Chưa có file nào thì tạo `CLAUDE.md` chỉ gồm mục này.
````markdown
## Hỏi số liệu công ty
Khi cần số liệu công ty (doanh thu, công nợ, tồn kho, mua hàng, sản xuất, ngân sách, nhân sự), đọc `kho-du-lieu/HUONG-DAN-AI.md` trước rồi làm theo. Không đoán số, không lấy số từ file cũ.
```powershell
py kho-du-lieu/hoi_kho.py thu                          # thử kết nối, xem giờ của số liệu
py kho-du-lieu/hoi_kho.py kho-du-lieu/nhap/<ten>.sql   # chạy một câu SQL, chỉ đọc
```
Lệnh `cai` (nhập mật khẩu) do người dùng tự chạy.
````

**Bước 4. Thử.** Mở AI trong harness như mọi ngày, hỏi: "Dữ liệu kho cập nhật tới lúc nào?"

## Cần nhớ
- AI có thể nhầm. Trước khi quyết định theo một con số, hỏi lại: "Số này lấy từ đâu, lọc những gì?"
- AI nói "định nghĩa chưa được duyệt" thì chỉ dùng số đó để tham khảo.
- Những gì AI đọc sẽ được gửi tới dịch vụ AI, kể cả thông tin nhân sự, nên chỉ dùng tài khoản AI của công ty.
- Không cho người khác mượn tài khoản kho. Mất máy hoặc nghi lộ mật khẩu thì báo người quản trị ngay.

## Khi gặp lỗi
| Hiện ra | Cách xử lý |
|---|---|
| Không tới được máy chủ | Bật Tailscale, xem có đúng email và đúng mạng công ty không |
| Sai tài khoản hoặc mật khẩu | Làm lại bước 2 |
| Chưa cài thư viện | Dán lại dòng cuối của bước 1 |
| `py` is not recognized | Cài Python, rồi mở PowerShell mới |
| AI không biết tới kho | Xem lại mục ở bước 3, rồi mở lại AI |

**Cập nhật bản mới:** xoá thư mục `kho-du-lieu` rồi làm lại bước 1. Không phải nhập lại mật khẩu.
**Gỡ:** xoá thư mục `kho-du-lieu`, mục đã thêm ở bước 3, và thư mục `.kho_du_lieu` trong thư mục người dùng.

**Máy Mac:** dùng Terminal, gõ `python3` thay cho `py`, kể cả trong mục ở bước 3. Ở bước 1, bấm **Code → Download ZIP** trên trang này, giải nén vào harness, đổi tên thư mục thành `kho-du-lieu`, rồi chạy `python3 -m pip install "psycopg[binary]"`.
