1.1. Input / Output & xu ly 5 bay du lieu
- clean_chars(chars):
  + Input: chars (thuong la str, co the rong, chua khoang trang, chu thuong, ky tu lap).
  + Output: list[str] gom cac ky tu khong khoang trang, viet hoa, duy nhat, sap xep tang dan. Voi " b a 1 a " -> ["1", "A", "B"] (Bay 1). Neu chars rong hoac toan khoang trang -> [].
- count_codes(chars, length):
  + Input: chars (str), length (int).
  + Output: int - so ma hop le do dai length.
  + length < 0 hoac bo ky tu rong (n == 0): 0 (Bay 2).
  + length == 0: 1 (mot ma rong "") (Bay 2).
  + length == 1: n (so ky tu sau khi lam sach).
  + length >= 2 va n == 1: 0 vi ky tu thu 2 bat buoc trung ky tu dau (Bay 3).
- generate_codes(chars, length):
  + Input: chars (str), length (int).
  + Output: list[str] xep tang dan theo thu tu tu dien.
  + length < 0 hoac n == 0: [] (Bay 2).
  + length == 0: [""] (Bay 2).
  + length >= 2 va n == 1: [] (Bay 3).
- codes_message(chars, length):
  + Input: chars (str), length (int).
  + Output: str:
  + length <= 0 hoac clean_chars(chars) rong: "Cau hinh ma khong hop le." (Bay 2).
  + Tinh total = count_codes(chars, length) truoc (Bay 4).
  + Neu total == 0: "Khong sinh duoc ma nao voi cau hinh nay." (Bay 3).
  + Neu total > 100000: "Co {total} ma, vuot gioi han 100000 ma moi lan sinh." (Bay 4).
  + Nguoc lai (1 <= total <= 100000): goi codes = generate_codes(chars, length), lay toi da 3 vi du dau ", ".join(codes[:3]), tra ve "Da sinh {total} ma, vi du: {', '.join(codes[:3])}".

1.2. Kiem tra de quy & ly do dung vong lap
Ham de quy count_codes va generate_codes:
- 3 cau hoi kiem tra (Lesson 01):
  1. Base case co dung khong? Co, dung o length == 0 (tra ve 1 / [""]) hoac length == 1 (tra ve n / danh sach tung ky tu da lam sach) hoac length < 0 / n == 0.
  2. Bai toan con co thu nho ve base case khong? Co, moi loi goi giam length di 1 (L -> L - 1).
  3. Cong thuc gop co dung ban chat khong? Co: voi moi ma hop le do dai L - 1 ket thuc bang ky tu c, noi them moi ky tu x != c trong bo ky tu da xep tang dan se tao ra moi ma hop le do dai L khong co hai ky tu canh nhau trung nhau, khong trung lap.
- Do sau call stack lon nhat: Bang length (vi du length = 12 thi do sau toi da la 12, rat nho so voi gioi han mac dinh cua Python).

Vi sao clean_chars va codes_message dung vong lap thay vi de quy?
- clean_chars: Duyet tuyen tinh tung ky tu trong chuoi dau vao de loc khoang trang, doi chu hoa, loai trung va sap xep la thao tac tuan tu theo du lieu dau vao; dung vong lap/set/sort truc tiep, ro rang va tranh tao khung goi ham khong can thiet.
- codes_message: La ham dieu phoi re nhanh kiem tra dieu kien hop le, goi dem, so sanh nguong 100000, roi moi goi sinh ma va ghep chuoi vi du - khong co cau truc bai toan con tu lap lai theo do sau.

1.3. Cong thuc de quy cho so ma & kiem tra tay ("AB12")
- Lap cong thuc: Goi n la so ky tu sau clean_chars(chars).
  + Voi L = 1: co n ma ("A", "B", "1", "2"), moi ky tu xuat hien o cuoi dung 1 lan.
  + Voi moi ma do dai L - 1, co n - 1 lua chon ky tu tiep theo khac ky tu cuoi cung cua ma do. Do moi ma dai L - 1 deu co the noi them dung n - 1 ky tu hop le:
    count(L) = count(L - 1) * (n - 1)   (voi L >= 2)
    (Tuong duong count(L) = n * (n - 1)^(L - 1) cho L >= 1, va count(0) = 1).
- Kiem tra voi "AB12" (n = 4, ky tu ["1", "2", "A", "B"]):
  + Do dai L = 1: 4 ma ("1", "2", "A", "B") -> so ma = 4.
  + Liet ke tay do dai L = 2 (noi ky tu khac ky tu cuoi cua ma dai 1):
    Tu "1": "12", "1A", "1B" (3 ma)
    Tu "2": "21", "2A", "2B" (3 ma)
    Tu "A": "A1", "A2", "AB" (3 ma)
    Tu "B": "B1", "B2", "BA" (3 ma)
    Tong cong: 3 * 4 = 12 ma - khop cong thuc 4 * (4 - 1) = 12.
  + Do dai L = 3: Theo cong thuc, so ma la 12 * (4 - 1) = 36 ma (khop kich ban chay thu: "Da sinh 36 ma, vi du: 121, 12A, 12B").

1.4. Qua trinh generate_codes("AB1", 2) & thu tu tu dien
- Bo ky tu sau lam sach & xep tang dan: ["1", "A", "B"].
- Loi goi generate_codes("AB1", 2) goi generate_codes("AB1", 1), tra ve danh sach ma dai 1 theo thu tu tang dan: ["1", "A", "B"].
- Voi tung ma prev trong ["1", "A", "B"], duyet ch lan luot qua ["1", "A", "B"] (da tang dan), bo qua neu ch == prev[-1], con lai ghep prev + ch:
  + prev = "1" -> noi "A", "B" -> "1A", "1B"
  + prev = "A" -> noi "1", "B" -> "A1", "AB"
  + prev = "B" -> noi "1", "A" -> "B1", "BA"
- Vi sao ket qua tu dong tang dan? Trong danh sach ma dai L - 1, cac ma da sap xep tang dan theo ky tu dau (va cac vi tri truoc do). Khi duyet prev theo thu tu tang dan va voi moi prev duyet ky tu noi them ch cung theo thu tu tang dan, cac chuoi tao ra se giu nguyen thu tu tu dien tang dan ("1A" < "1B" < "A1" < "AB" < "B1" < "BA").

1.5. Do phuc tap & ly do goi count_codes truoc
- count_codes(chars, length):
  + Thoi gian: O(L) (chi di qua L buoc de quy voi phep nhan so hoc, khong tao danh sach ma).
  + Khong gian (ke ca call stack): O(L).
- generate_codes(chars, length):
  + Goi M = count_codes(chars, length) la tong so ma dau ra (M ~ n * (n - 1)^(L - 1)).
  + Thoi gian: O(M * n) (hoac O(n^L)) vi moi ma do dai L - 1 thu noi voi n ky tu de sinh ra cac ma dai L.
  + Khong gian (ke ca call stack va danh sach ket qua): O(M * L + L) de luu toan bo ma sinh ra va khung de quy.
- Vi sao codes_message phai goi count_codes truoc? De biet chinh xac tong so ma chi trong O(L) ma khong sinh danh sach. Neu so ma vuot 100000 (nhu "0123456789" do dai 12 co 313810596090 ma), he thong bao ngay trong chua toi 1 giay ma khong ton RAM va thoi gian sinh hang tram ty chuoi.

3.1. Tìm hiểu itertools.product
Sinh ra gì & theo thứ tự nào: itertools.product(iterable, repeat=L) tạo ra tích Đề-các của iterable lặp lại L lần, mỗi phần tử là một tuple gồm L phần tử theo thứ tự từ điển của iterable đầu vào.

Vì sao trả về từng bộ một (iterator / lazy): Nó sinh từng bộ khi được yêu cầu (thay vì dựng sẵn toàn bộ list trong RAM), giúp tiết kiệm bộ nhớ ban đầu khi duyệt qua không gian tổ hợp lớn.

