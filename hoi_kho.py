"""Hỏi kho dữ liệu bằng một câu SQL. Chỉ đọc.

    hoi_kho.py cai                      nhập địa chỉ máy chủ, tài khoản, mật khẩu (làm một lần)
    hoi_kho.py thu                      thử kết nối, xem giờ của số liệu
    hoi_kho.py cau.sql [--dong 500]     chạy câu SQL trong file, in tối đa 200 dòng nếu không ghi --dong
    hoi_kho.py - < cau.sql              như trên, đọc SQL từ đầu vào

Windows gọi bằng `py hoi_kho.py ...`, Mac bằng `python3 hoi_kho.py ...`.
Mật khẩu lưu ở thư mục .kho_du_lieu trong thư mục người dùng, không nằm cạnh file này.
"""
import argparse
import getpass
import json
import os
import sys
from pathlib import Path

CAU_HINH = Path.home() / '.kho_du_lieu' / 'cau_hinh.json'
DONG_TOI_DA = 5000

for luong in (sys.stdout, sys.stderr):   # cửa sổ Windows mặc định không in được tiếng Việt
    luong.reconfigure(encoding='utf-8')


def dung(chu):
    print(chu, file=sys.stderr)
    sys.exit(1)


try:
    import psycopg
except ImportError:
    dung('Chưa cài thư viện. Gõ: py -m pip install "psycopg[binary]"   (Mac: python3 -m pip install "psycopg[binary]")')


def cai():
    print('Nhập thông tin được cấp. Mật khẩu gõ vào sẽ không hiện chữ.')
    d = {'host': input('Địa chỉ máy chủ: ').strip(), 'user': input('Tài khoản: ').strip(),
         'password': getpass.getpass('Mật khẩu: ')}
    if not all(d.values()):
        dung('Còn ô để trống, chưa lưu gì. Chạy lại lệnh cai.')
    CAU_HINH.parent.mkdir(mode=0o700, exist_ok=True)
    CAU_HINH.unlink(missing_ok=True)
    with os.fdopen(os.open(CAU_HINH, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w', encoding='utf-8') as f:
        json.dump(d, f)
    print('Đã lưu. Đang thử kết nối...')
    thu()


def ket_noi():
    if not CAU_HINH.exists():
        dung('Chưa cài đặt. Người dùng chạy lệnh cai trước (xem HUONG-DAN.md).')
    try:
        d = json.loads(CAU_HINH.read_text(encoding='utf-8'))
        c = psycopg.connect(dbname='dwh_tai_cau_truc', port=5432, connect_timeout=10, application_name='hoi_kho', **d)
    except psycopg.OperationalError as e:
        loi = str(e)
        if 'password authentication failed' in loi or 'no password supplied' in loi:
            dung('Sai tài khoản hoặc mật khẩu. Chạy lại lệnh cai để nhập lại.')
        if 'too many connections' in loi:
            dung('Tài khoản đang mở quá nhiều kết nối. Đợi các câu đang chạy xong rồi thử lại.')
        dung('Không tới được máy chủ. Kiểm tra: Tailscale đã bật và đăng nhập đúng tài khoản chưa, '
             'địa chỉ máy chủ có gõ đúng không. Vẫn không được thì báo người quản trị kho.')
    c.read_only = True
    c.execute("SET LOCAL statement_timeout = '2min'")
    return c


def chay(cau, dong):
    with ket_noi() as c:
        cur = c.cursor()
        so = 0
        try:
            for hang in cur.stream(cau):   # đọc tới đâu lấy tới đó, câu trả hàng triệu dòng không làm đầy máy
                if so == 0:
                    print(' | '.join(x.name for x in cur.description))
                if so == dong:
                    print(f'--- BỊ CẮT: mới in {dong} dòng đầu, còn nữa. Đừng cộng tay phần này; dùng SUM, COUNT, GROUP BY trong SQL.')
                    return
                print(' | '.join('' if v is None else str(v) for v in hang))
                so += 1
        except psycopg.errors.QueryCanceled:
            dung('Câu hỏi chạy quá 2 phút nên bị ngắt. Thu hẹp kỳ, lọc bớt hoặc tổng hợp trước rồi mới nối bảng.')
        except (psycopg.errors.ReadOnlySqlTransaction, psycopg.errors.InsufficientPrivilege) as e:
            dung(f'Không được phép: tài khoản này chỉ đọc. ({e.diag.message_primary})')
        except psycopg.OperationalError:
            dung('Mất kết nối giữa chừng. Kiểm tra Tailscale rồi chạy lại.')
        except psycopg.Error as e:
            dung('Câu SQL có lỗi: ' + (e.diag.message_primary or str(e)).strip()
                 + (f'\nGợi ý: {e.diag.message_hint}' if e.diag.message_hint else ''))
        print(f'--- {so} dòng, đã đủ')


def thu():
    with ket_noi() as c:
        ai, bang = c.execute('SELECT current_user, (SELECT count(*) FROM tu_dien.bang)').fetchone()
        gio, = c.execute("SELECT to_char(max(thoi_diem_dong_bo) AT TIME ZONE 'Asia/Ho_Chi_Minh', 'HH24:MI DD/MM/YYYY') "
                         "FROM staging.stg_lark__dong_bo").fetchone()
    print(f'ĐẠT: đã vào kho bằng tài khoản {ai}, có {bang} bảng. Số liệu lấy từ Lark lúc {gio}.')


def doc_sql(tep):
    try:
        b = sys.stdin.buffer.read() if tep == '-' else Path(tep).read_bytes()
        chu = b.decode('utf-16' if b[:2] in (b'\xff\xfe', b'\xfe\xff') else 'utf-8-sig').strip()
    except FileNotFoundError:
        dung(f'Không thấy file {tep}')
    except UnicodeDecodeError:
        dung('File SQL phải lưu dạng UTF-8')
    return chu or dung('Câu SQL đang trống')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('viec', help='cai, thu, đường dẫn file .sql, hoặc -')
    p.add_argument('--dong', type=int, default=200, help=f'số dòng in tối đa, mặc định 200, nhiều nhất {DONG_TOI_DA}')
    a = p.parse_args()
    if a.viec == 'cai':
        cai()
    elif a.viec == 'thu':
        thu()
    else:
        chay(doc_sql(a.viec), max(1, min(a.dong, DONG_TOI_DA)))


if __name__ == '__main__':
    main()
