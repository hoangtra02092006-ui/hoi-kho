# Nối harness của bạn vào kho dữ liệu công ty

Làm một lần, khoảng 15 phút. Xong thì hỏi số liệu công ty ngay trong harness bạn đang dùng. Các file sẵn có của bạn giữ nguyên, trừ một mục bạn tự thêm ở bước 6.

Làm từng bước. Thấy đúng kết quả ở dòng 👉 rồi mới sang bước sau. Vướng thì chụp màn hình gửi người quản trị, **đừng chụp mật khẩu**.

## Người quản trị đưa bạn 4 thứ
1. Thư mời Tailscale, gửi vào email của bạn
2. Tên mạng Tailscale của công ty
3. Địa chỉ máy chủ
4. Tài khoản và mật khẩu kho

---

## Bước 1. Nhận lời mời Tailscale
Tailscale là đường riêng để máy bạn đi vào kho.
1. Mở thư mời trong email, bấm nút nhận lời mời.
2. Đăng nhập bằng **chính email nhận được thư**.
3. Hiện **User approval required** thì nhắn người quản trị: "Duyệt giúp tôi". Chờ họ báo đã duyệt.

👉 Người quản trị báo đã duyệt.

## Bước 2. Cài Tailscale
1. Mở https://tailscale.com/download, tải bản Windows, cài đặt.
2. Bấm **Log in**, đăng nhập bằng email ở bước 1.
3. Hiện **Select a tailnet**: chọn dòng là **tên mạng của công ty**. Đừng chọn dòng trùng email của bạn. Bấm **Connect**.

👉 Bấm biểu tượng Tailscale ở góc dưới bên phải màn hình, thấy **Connected**.

## Bước 3. Cài Python
Mở https://www.python.org/downloads/, tải về, cài theo mặc định. Máy đã có Python thì bỏ qua.

## Bước 4. Tải bộ kết nối vào harness
1. Mở thư mục harness của bạn bằng File Explorer (thư mục bạn vẫn mở AI để làm việc).
2. Bấm vào **thanh địa chỉ** ở trên cùng, xoá chữ trong đó, gõ `powershell` rồi nhấn Enter. Một cửa sổ lệnh hiện ra, đứng sẵn trong thư mục đó.
3. Chép cả đoạn này, bấm chuột phải vào cửa sổ để dán, nhấn Enter:
   ```powershell
   Invoke-WebRequest https://github.com/hoangtra02092006-ui/hoi-kho/archive/refs/heads/main.zip -OutFile kho.zip
   Expand-Archive kho.zip .
   Rename-Item hoi-kho-main kho-du-lieu
   Remove-Item kho.zip
   py -m pip install "psycopg[binary]"
   ```

👉 Trong harness có thêm thư mục `kho-du-lieu`, và dòng cuối trong cửa sổ có chữ `Successfully installed` hoặc `Requirement already satisfied`.

## Bước 5. Nhập tài khoản kho
Vẫn trong cửa sổ đó, dán:
```powershell
py kho-du-lieu/hoi_kho.py cai
```
Máy hỏi ba câu, gõ xong mỗi câu thì nhấn Enter:

| Máy hỏi | Bạn gõ |
|---|---|
| `Địa chỉ máy chủ:` | Địa chỉ được đưa |
| `Tài khoản:` | Tài khoản được đưa |
| `Mật khẩu:` | Mật khẩu được đưa. **Gõ không hiện chữ là bình thường** |

👉 Hiện dòng bắt đầu bằng **ĐẠT**.

Máy nhớ luôn, lần sau không phải nhập lại, kể cả khi tắt máy.

## Bước 6. Báo cho AI biết có kho
1. Vẫn trong cửa sổ đó, gõ `notepad CLAUDE.md`. Harness dùng file khác, ví dụ `AGENTS.md`, thì thay tên. Máy hỏi có tạo file mới không thì chọn **Yes**.
2. Kéo xuống cuối file, dán thêm mục này. Không xoá gì có sẵn:
   ````markdown
   ## Hỏi số liệu công ty
   Khi cần số liệu công ty (doanh thu, công nợ, tồn kho, mua hàng, sản xuất, ngân sách, nhân sự), đọc `kho-du-lieu/HUONG-DAN-AI.md` trước rồi làm theo. Không đoán số, không lấy số từ file cũ.
   ```powershell
   py kho-du-lieu/hoi_kho.py thu                          # thử kết nối, xem giờ của số liệu
   py kho-du-lieu/hoi_kho.py kho-du-lieu/nhap/<ten>.sql   # chạy một câu SQL, chỉ đọc
   ```
   Lệnh `cai` (nhập mật khẩu) do người dùng tự chạy.
   ````
3. Bấm **Ctrl+S**, đóng Notepad.

## Bước 7. Hỏi thử
Đóng AI nếu đang mở, mở lại trong harness như mọi ngày, rồi hỏi:
> Dữ liệu kho cập nhật tới lúc nào?

AI xin phép chạy `hoi_kho.py` thì đồng ý.

👉 AI trả lời ngày giờ cách hiện tại không quá khoảng một tiếng. Xong!

---

## Dùng hằng ngày
Chỉ cần Tailscale đang **Connected**, mở harness và hỏi.
- AI có thể nhầm. Trước khi quyết định theo một con số, hỏi lại: "Số này lấy từ đâu, lọc những gì?"
- AI nói "định nghĩa chưa được duyệt" thì chỉ dùng số đó để tham khảo.
- Tài khoản này xem được cả thông tin nhân sự. Những gì AI đọc sẽ gửi tới dịch vụ AI, nên chỉ dùng tài khoản AI của công ty, và khoá màn hình khi rời máy.
- Mất máy hoặc nghi lộ mật khẩu: báo người quản trị ngay.

## Khi gặp lỗi
| Hiện ra | Cách xử lý |
|---|---|
| Không tới được máy chủ | Bật Tailscale. Đang Connected mà vẫn lỗi thì có thể chọn nhầm mạng, hoặc chưa được mở quyền: báo người quản trị |
| Sai tài khoản hoặc mật khẩu | Làm lại bước 5 |
| Chưa cài thư viện | Dán lại dòng cuối của đoạn lệnh ở bước 4 |
| `py` is not recognized | Làm lại bước 3, rồi mở cửa sổ lệnh mới |
| `kho-du-lieu` already exists | Đã tải rồi, sang bước 5 |
| AI không biết tới kho | Xem lại bước 6, rồi mở lại AI |

**Lấy bản mới:** xoá thư mục `kho-du-lieu`, làm lại bước 4. Không phải nhập lại mật khẩu.
**Gỡ hẳn:** xoá thư mục `kho-du-lieu`, mục đã thêm ở bước 6, và thư mục `.kho_du_lieu` trong thư mục người dùng (nơi lưu mật khẩu).

**Máy Mac:** mở Terminal, gõ `cd ` rồi kéo thư mục harness vào cửa sổ và nhấn Enter. Mọi chỗ `py` thay bằng `python3`, kể cả trong mục ở bước 6. Ở bước 4, bấm **Code → Download ZIP** trên trang này, giải nén vào harness, đổi tên thành `kho-du-lieu`, rồi chạy `python3 -m pip install "psycopg[binary]"`.
