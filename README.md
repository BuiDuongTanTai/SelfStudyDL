# AI Engineering (NLP/LLMs + DSA) — 10-Week Portfolio

Lộ trình thực hành **10 tuần / 70 ngày** (`21/12/2026 – 28/02/2027`, `49.5h/tuần`, Chủ Nhật nghỉ học DL/Dự án và chỉ luyện NeetCode `1.5h`).

## Lộ trình 5 Dự án Portfolio

| # | Dự án | Tuần | Trọng tâm kỹ thuật | Thư mục | Trạng thái |
|---|---|---|---|---|---|
| 1 | **Mini-Autograd Engine** | Tuần 1 | Đồ thị tính toán, Backpropagation, ReLU/Tanh, MLP thuần Python, pytest | [`projects/01-mini-autograd`](projects/01-mini-autograd) | Chưa bắt đầu |
| 2 | **Character-level Language Model** | Tuần 2 | Bigram, MLP LM, Embedding, BatchNorm, Kaiming Init, Sampling | [`projects/02-char-level-lm`](projects/02-char-level-lm) | Chưa bắt đầu |
| 3 | **PyTorch Text Classification & Attention** | Tuần 3–4 | Modular PyTorch, Custom Dataset/DataLoader, Bi-LSTM, Scaled Dot-Product Attention, MLflow/TensorBoard | [`projects/03-pytorch-text-classification`](projects/03-pytorch-text-classification) | Chưa bắt đầu |
| 4 | **LLM From Scratch + LoRA** | Tuần 5–6 | BPE Tokenizer, Decoder-only Transformer (GPT-2 124M), Instruction Finetuning, LoRA, DPO | [`projects/04-llm-from-scratch-lora`](projects/04-llm-from-scratch-lora) | Chưa bắt đầu |
| 5 | **Production RAG / Agent System (Capstone)** | Tuần 7–9 | Vector Search (FAISS/Chroma), Tool Use, Evaluation, MLflow, FastAPI, Docker, GitHub Actions CI/CD | [`projects/05-production-rag-agent`](projects/05-production-rag-agent) | Chưa bắt đầu |

## Cấu trúc thư mục

```text
ai-nlp-llms-portfolio/
├── foundations/          # Bài tập nền tảng Toán, NumPy, Matplotlib (Tuần 1)
├── projects/             # 5 dự án chính xuyên suốt 10 tuần
├── neetcode/             # Lời giải NeetCode phân nhóm theo chủ đề DSA
├── tests/                # Unit tests & kiểm tra môi trường
└── requirements.txt      # Thư viện Python cơ bản chạy local
```

## Thiết lập môi trường nhanh (Windows PowerShell)

```powershell
# (Tùy chọn) Tạo môi trường ảo độc lập bằng venv có sẵn của Python 3.12
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Kiểm tra môi trường & chạy bài mẫu Ngày 1
python foundations/week01_day01_numpy_basics.py
pytest -q
```

> **Lưu ý phần cứng:** Máy local chạy CPU (đủ mượt cho Tuần 1–4 và NeetCode). Từ Tuần 5 (huấn luyện GPT-2 / LoRA), dùng Google Colab hoặc Kaggle GPU.

## Quy tắc giữ nhịp hằng ngày
- **Mốc tối thiểu (Minimum Viable Day):** 1 bài NeetCode + 1 block DL (2h) + 1 commit GitHub.
- **Check-in cuối ngày (`21:15 – 22:00`):** Push commit lên GitHub và cập nhật tiến độ vào Google Sheet.
- **Chủ Nhật:** Nghỉ học DL & Dự án, chỉ luyện/ôn NeetCode `1.5h` (`10:15 – 11:45`).
