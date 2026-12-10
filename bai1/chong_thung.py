"""Chồng thùng hàng trên kệ kho Tiki, quản lý bằng ngăn xếp."""


class BoxStack:
    # Thùng đặt sau cùng nằm trên cùng và được lấy ra trước.
    # Dùng cuối list làm đỉnh ngăn xếp để push/pop nhanh.
    # Chồng rỗng: pop() và peek() báo IndexError("ngăn xếp rỗng").

    def __init__(self):
        self._items = []

    def push(self, box):
        # Thêm thùng vào cuối list (đỉnh ngăn xếp).
        self._items.append(box)

    def pop(self):
        # Kiểm tra rỗng trước khi lấy thùng.
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        # pop() không truyền chỉ số sẽ lấy phần tử cuối list.
        return self._items.pop()

    def peek(self):
        # Không lấy thùng, chỉ xem phần tử cuối list.
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


if __name__ == "__main__":
    shelf = BoxStack()

    for box in ("TH01", "TH02", "TH03"):
        shelf.push(box)

    print("Thùng trên cùng:", shelf.peek())
    print("Lấy ra:", shelf.pop(), "| còn", shelf.size(),
          "thùng, trên cùng:", shelf.peek())
    print("Lấy tiếp:", shelf.pop(), shelf.pop(),
          "| rỗng:", shelf.is_empty())

    try:
        shelf.peek()
    except IndexError as error:
        print("Xem chồng rỗng:", error)
