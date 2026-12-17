# Project 2 — Character-level Language Model From Scratch (Tuần 2)

Mục tiêu: Xây dựng mô hình ngôn ngữ mức ký tự từ đầu (`Bigram` → `MLP` → `BatchNorm & Kaiming Init` → ý tưởng `WaveNet`) theo `nn-zero-to-hero (makemore)`.

## Checklist hoàn thành (Tuần 2: 28/12 – 02/01)
- [ ] Baseline Bigram (đếm tần suất & neural net 1 lớp)
- [ ] MLP Language Model với Embedding + chia Train/Val/Test
- [ ] Bảng so sánh `val loss` cho 3 cấu hình Embedding / Context Length
- [ ] Tích hợp BatchNorm + Kaiming Init + biểu đồ loss trước/sau
- [ ] Mẫu văn bản sinh ra từ mô hình
