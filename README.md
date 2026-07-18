# 💬 Named Entity Recognition using Deep Learning & Transformers

## 📌 Project Overview

This project presents a complete end-to-end **Named Entity Recognition (NER)** pipeline developed using Deep Learning and Transformer architectures.

The objective is to automatically identify and classify named entities from raw text into predefined categories including **Person (PER), Organization (ORG), Location (LOC), and Miscellaneous (MISC)**.

The project covers the complete NLP workflow starting from data exploration and preprocessing through model development, evaluation, comparison, and deployment using **Gradio**.

Four different architectures were implemented and compared:

- LSTM
- Bidirectional LSTM (BiLSTM)
- BiLSTM + CRF
- DistilBERT Transformer

The final deployed model is **DistilBERT**, selected for its superior contextual understanding and state-of-the-art sequence labeling performance.

![Application Demo](assets/ApplicationDemo.mp4)
---

# 📂 Project Workflow

## 1️⃣ Dataset

**CoNLL-2003 Named Entity Recognition Dataset**

### Dataset Statistics

- Training Sentences: **14,987**
- Validation Sentences: **3,466**
- Test Sentences: **3,684**
- Language: English

### Entity Categories

- Person (PER)
- Organization (ORG)
- Location (LOC)
- Miscellaneous (MISC)

The dataset follows the **IOB2 (Inside-Outside-Beginning)** tagging scheme, where each token is assigned one of the following labels:

- **B** → Beginning of an entity
- **I** → Inside an entity
- **O** → Outside any entity

---

## 2️⃣ Exploratory Data Analysis (EDA)

Comprehensive exploratory data analysis was performed before model development.

### Analysis Included

- Sentence length distribution
- Entity frequency analysis
- Entity type distribution
- POS tag analysis
- Chunk tag analysis
- Named entity statistics
- Sequence length percentile analysis
- Out-of-Vocabulary (OOV) analysis
- Dataset imbalance inspection

### Key Sequence Statistics

- Median Sentence Length: **9 tokens**
- 75th Percentile: **21 tokens**
- 95th Percentile: **37 tokens**
- Maximum Length: **113 tokens**

These statistics were used to determine the optimal sequence length during preprocessing.

---

## 3️⃣ Data Preprocessing

A complete preprocessing pipeline was implemented before model training.

### Applied Steps

- Vocabulary construction
- Word indexing
- Label encoding
- IOB tag encoding
- Sequence padding
- Attention mask generation
- Token-label alignment
- Train / Validation / Test split
- Unknown word handling
- Transformer token alignment

---

## 4️⃣ Word Embeddings

Traditional deep learning models were initialized using **pre-trained GloVe embeddings**.

### Embedding Configuration

- Embedding Source: **GloVe 6B**
- Embedding Dimension: **100**
- Vocabulary Size: **23,625**
- Final Embedding Coverage: **88.93%**

Using pre-trained embeddings significantly improved semantic representations compared to random initialization.

---

## 5️⃣ Deep Learning Models

Four different architectures were implemented and compared.

### Models

- LSTM
- Bidirectional LSTM
- BiLSTM + CRF
- DistilBERT

The first three architectures were implemented entirely from scratch using **PyTorch**, while DistilBERT was fine-tuned using the **Hugging Face Transformers** library.

---

## 6️⃣ Model Training

Different training pipelines were used for recurrent and transformer-based architectures.

### Deep Learning Models

- PyTorch
- Adam Optimizer
- CrossEntropy Loss
- Model Checkpoint
- Dropout Regularization
- Early Best Model Saving

### Transformer

- Hugging Face Trainer API
- AutoTokenizer
- AutoModelForTokenClassification
- Dynamic Padding
- Data Collator
- Mixed Precision Training (FP16)

---

## 7️⃣ Model Evaluation

Models were evaluated using **SeqEval**, the standard evaluation library for Named Entity Recognition.

### Evaluation Metrics

- Precision
- Recall
- F1 Score
- Classification Report
- Per-Entity Evaluation
- Sequence-Level Metrics

---

# 📊 Final Model Performance

| Model | Precision | Recall | F1 Score |
|---------|----------:|--------:|---------:|
| LSTM | 0.7538 | 0.6064 | **0.6721** |
| BiLSTM | 0.8054 | 0.6304 | **0.7072** |
| BiLSTM + CRF | 0.8132 | 0.6604 | **0.7289** |
| DistilBERT | **0.8902** | **0.9038** | **0.8970** |

---

## 🏆 Final Deployed Model

Although all four architectures produced competitive results, **DistilBERT** was selected for deployment because it achieved the highest performance across all evaluation metrics.

### Why DistilBERT?

- Highest Precision
- Highest Recall
- Highest F1 Score
- Contextual token representations
- Superior entity boundary detection
- Better handling of ambiguous words
- Faster inference than BERT while maintaining excellent accuracy

Note: The fine-tuned DistilBERT model is not included because it exceeds GitHub's file size limit.

Download it from Hugging Face and place it inside:
models/distilbert/
---

## 8️⃣ Gradio Web Application

A production-ready interactive web application was developed using **Gradio**.

### Features

- Real-time Named Entity Recognition
- Multi-paragraph text support
- Color-coded entity highlighting
- Entity confidence scores
- Prediction summary table
- Interactive example sentences
- Responsive SaaS-inspired dashboard
- Modern custom UI with CSS animations

---

# 📊 Key Findings

- Pre-trained GloVe embeddings significantly improved recurrent model performance.
- Bidirectional context consistently outperformed the vanilla LSTM architecture.
- Adding a CRF layer improved entity boundary consistency and reduced invalid tag sequences.
- DistilBERT dramatically outperformed all recurrent models due to contextualized embeddings and self-attention.
- Transformer-based models provide the best balance between precision, recall, and overall F1 score for NER tasks.

---

# ⚠️ Project Limitations

- Supports English text only.
- Trained exclusively on the CoNLL-2003 dataset.
- DistilBERT requires more computational resources during training.
- Rare entity types remain more challenging due to class imbalance.

---

# 💡 Future Improvements

- Fine-tune larger Transformer models (BERT, RoBERTa, DeBERTa, ModernBERT)
- Add multilingual Named Entity Recognition
- Integrate Explainable AI (SHAP / Captum)
- Export models to ONNX for faster inference
- Build a REST API using FastAPI
- Dockerize the application
- Deploy on Hugging Face Spaces, Azure, or AWS
- Support custom entity training

---

# 🛠️ Technologies Used

## Deep Learning

- Python
- PyTorch
- Hugging Face Transformers
- TorchCRF

## Natural Language Processing

- SeqEval
- GloVe Embeddings
- Tokenization
- IOB Tagging
- Named Entity Recognition

## Data Analysis

- Pandas
- NumPy
- Matplotlib
- Scikit-learn

## Deployment

- Gradio

## Development

- VS Code
- Jupyter Notebook
- Git
- GitHub

---

# 📁 Project Structure

```text
Named-Entity-Recognition/
│
├── assets/
│
├── data/
│   ├── raw/
│   └── processed/
│   └── embeddings/
│
├── models/
│   ├── lstm_best.pt
│   ├── bilstm_best.pt
│   ├── bilstm_crf_best.pt
│   └── distilbert/
│
├── notebooks/
│   ├── EDA.ipynb
│   ├── preprocessing.ipynb
│   ├── modeling.ipynb
│   ├── training.ipynb
│   └── DistilBERT.ipynb
│
├── gradio/
│   ├── app.py
│   ├── predict.py
│   ├── utils.py
│   ├── theme.css
│
├── outputs/
│
├── requirements.txt
└── README.md
```

---

# 🚀 Running the Project

## 1. Clone the repository

```bash
git clone https://github.com/your-username/Named-Entity-Recognition.git
```

---

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Run the Gradio application

```bash
python gradio/app.py
```

---

## 4. Open your browser

```
http://127.0.0.1:7860
```

---

# 🖼️ Application Preview

## 1. Dashboard

![Dashboard](assets/home.png)

---

## 2. Models & Dataset Details

![Models & Dataset Details](assets/models_dataset_details.png)

---

## 3. Entity Recognition Results

![Results](assets/result.png)

---

## 4. Model Information

![Model](assets/model_info.png)

---

# 👨‍💻 Author

**Mohammed Mokhtar**

Faculty of Computers & Artificial Intelligence — Cairo University

**AI Engineer | Full Stack .NET Developer | Machine Learning | Deep Learning | NLP | Computer Vision | React | Next.js | ASP.NET Core | PyTorch | Hugging Face Transformers | Gradio**