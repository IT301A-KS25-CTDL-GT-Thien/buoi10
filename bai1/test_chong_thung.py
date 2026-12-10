import pytest
from chong_thung import BoxStack


def make(*boxes):
    stack = BoxStack()
    for box in boxes:
        stack.push(box)
    return stack


def test_vao_sau_ra_truoc():
    stack = make("TH01", "TH02", "TH03")
    assert [stack.pop(), stack.pop(), stack.pop()] == [
        "TH03", "TH02", "TH01"
    ]


def test_peek_khong_lay():
    stack = make("TH01", "TH02")
    assert stack.peek() == "TH02"
    assert stack.size() == 2
    stack.push("TH09")
    assert stack.peek() == "TH09"


def test_rong():
    stack = BoxStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.peek()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.pop()


def test_nhanh():
    import time

    stack = make(*range(100000))
    start = time.perf_counter()
    while not stack.is_empty():
        stack.pop()

    assert time.perf_counter() - start < 0.5, (
        "lấy hết 100.000 thùng phải dưới 0,5 giây"
    )
