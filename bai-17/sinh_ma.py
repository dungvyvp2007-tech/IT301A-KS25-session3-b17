def clean_chars(chars: str) -> list[str]:
    """Làm sạch bộ ký tự: bỏ khoảng trắng, viết hoa, loại trùng, xếp tăng dần."""
    if not isinstance(chars, str):
        return []
    unique_chars = {ch.upper() for ch in chars if not ch.isspace()}
    return sorted(unique_chars)


def count_codes(chars: str, length: int) -> int:
    """Đếm số mã độ dài length không có hai ký tự liền kề giống nhau bằng đệ quy."""
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        return 0
    valid_chars = clean_chars(chars)
    num_chars = len(valid_chars)
    if num_chars == 0:
        return 0
    if length == 0:
        return 1
    if length == 1:
        return num_chars
    if num_chars == 1:
        return 0
    return count_codes(chars, length - 1) * (num_chars - 1)


def generate_codes(chars: str, length: int) -> list[str]:
    """Sinh danh sách mã hợp lệ độ dài length xếp tăng dần bằng đệ quy."""
    if not isinstance(length, int) or isinstance(length, bool) or length < 0:
        return []
    valid_chars = clean_chars(chars)
    num_chars = len(valid_chars)
    if num_chars == 0:
        return []
    if length == 0:
        return [""]
    if length == 1:
        return list(valid_chars)
    if num_chars == 1:
        return []

    prev_codes = generate_codes(chars, length - 1)
    result: list[str] = []
    for code in prev_codes:
        last_char = code[-1]
        for ch in valid_chars:
            if ch != last_char:
                result.append(code + ch)
    return result


def codes_message(chars: str, length: int) -> str:
    """Trả về thông báo kết quả đếm/sinh mã theo giới hạn 100.000 mã."""
    if not isinstance(length, int) or isinstance(length, bool) or length <= 0:
        return "Cấu hình mã không hợp lệ."
    if not clean_chars(chars):
        return "Cấu hình mã không hợp lệ."

    total = count_codes(chars, length)
    if total == 0:
        return "Không sinh được mã nào với cấu hình này."
    if total > 100000:
        return f"Có {total} mã, vượt giới hạn 100000 mã mỗi lần sinh."

    codes = generate_codes(chars, length)
    examples = ", ".join(codes[:3])
    return f"Đã sinh {total} mã, ví dụ: {examples}"


if __name__ == "__main__":
    print(codes_message("AB12", 3))
    print(generate_codes("AB12", 2))
    print(codes_message("AB12", 2))
    print(codes_message("7", 3))
    print(codes_message("0123456789", 12))
    print(codes_message("", 3))
    all_alnum = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    print(f"Số mã dài 8 từ chữ A-Z và số 0-9: {count_codes(all_alnum, 8)}")