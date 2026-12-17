"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("M1")
    q.enqueue("M2")
    q.enqueue("M3")

    assert q.roi_hang("M3") is True
    assert q.to_list() == ["M1", "M2"]
    assert q.size() == 2
    assert q.head.value == "M1"
    assert q.tail.value == "M2"

    # Kiểm tra enqueue và dequeue vẫn chạy đúng sau khi xóa cuối
    q.enqueue("M4")
    assert q.to_list() == ["M1", "M2", "M4"]
    assert q.tail.value == "M4"
    assert q.dequeue() == "M1"
    assert q.size() == 2

def test_roi_may_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("M1")
    q.enqueue("M2")
    q.enqueue("M3")

    assert q.roi_hang("M1") is True
    assert q.to_list() == ["M2", "M3"]
    assert q.size() == 2
    assert q.head.value == "M2"
    assert q.tail.value == "M3"

    # Kiểm tra enqueue và dequeue vẫn chạy đúng sau khi xóa đầu
    q.enqueue("M4")
    assert q.to_list() == ["M2", "M3", "M4"]
    assert q.dequeue() == "M2"
    assert q.head.value == "M3"
    assert q.size() == 2