# Project 1 — Mini-Autograd Engine (Tuần 1)

Mục tiêu: Tự cài đặt bộ tính đạo hàm ngược (`Value`, đồ thị tính toán, `ReLU`/`Tanh`, `Neuron`/`Layer`/`MLP`) bằng Python thuần theo `nn-zero-to-hero Lecture 1 (micrograd)` và kiểm chứng gradient so với PyTorch bằng `pytest`.

## Checklist hoàn thành (Tuần 1: 24/12 – 26/12)
- [ ] `src/engine.py`: Class `Value` + `+`, `*`, `**`, `ReLU`, `Tanh`, `backward()`
- [ ] `src/nn.py`: `Neuron`, `Layer`, `MLP`
- [ ] `tests/test_engine.py`: Đối chiếu gradient với `torch.autograd`
- [ ] Biểu đồ training loss trên tập dữ liệu mẫu + cập nhật kết quả vào README này
