import itertools
import timeit

from sinh_ma import clean_chars, generate_codes


def generate_with_product(chars: str, length: int) -> list[str]:
    """Sinh mã bằng itertools.product rồi lọc các bộ có hai ký tự cạnh nhau trùng nhau."""
    if length < 0:
        return []
    valid_chars = clean_chars(chars)
    if not valid_chars:
        return []
    if length == 0:
        return [""]

    codes: list[str] = []
    for tup in itertools.product(valid_chars, repeat=length):
        if all(tup[i] != tup[i + 1] for i in range(length - 1)):
            codes.append("".join(tup))
    return codes


def main() -> None:
    sample_chars = "0123456789"
    n = len(clean_chars(sample_chars))

    for length in (3, 4, 5):
        rec_list = generate_codes(sample_chars, length)
        prod_list = generate_with_product(sample_chars, length)
        is_equal = rec_list == prod_list

        product_candidates = n ** length
        # Cách đệ quy chỉ xét các nhánh hợp lệ: n * (n - 1)^(length - 1)
        recursive_valid_steps = n * ((n - 1) ** (length - 1))

        t_rec = timeit.timeit(
            stmt=lambda: generate_codes(sample_chars, length),
            number=200,
        )
        t_prod = timeit.timeit(
            stmt=lambda: generate_with_product(sample_chars, length),
            number=200,
        )

        print(
            f"Length={length} | Equal={is_equal} | Count={len(rec_list)} | "
            f"Product tuples={product_candidates} | Recursive valid codes={recursive_valid_steps} | "
            f"generate_codes (200 runs)={t_rec:.4f}s | "
            f"itertools.product + filter (200 runs)={t_prod:.4f}s"
        )


if __name__ == "__main__":
    main()