# ReviewGuard

## AI-Powered Fake Review Detection & Analytics Platform for E-Commerce Brands

ReviewGuard is an end-to-end AI-driven system that detects fake and deceptive product reviews across major e-commerce platforms. It empowers brands and consumers with transparency by leveraging machine learning, feature engineering, and real-time analytics.
Whether you are a brand owner monitoring your reputation or a researcher exploring opinion spam detection, ReviewGuard provides a scalable, production-ready solution.

## 🚀 Features

### 1. Fake Review Detection (ML Core)
- AI-based Classification of reviews as Fake or Genuine
- 90.19% Accuracy using feature-engineered Logistic Regression
- Confidence score for every prediction
- Handles subtle linguistic and stylistic deception patterns

### 2. Multi-Platform Support
- Designed for Amazon, Flipkart, Myntra, Meesho
- Platform-wise analytics and breakdown
- Extensible scraping & ingestion architecture

### 3. Brand Analytics Dashboard
- Centralized dashboard for brands
- Platform-wise fake review percentage
- Recent reviews with ML predictions
- Visual charts and statistics (real-time)

### 4. API-Driven Architecture
- REST APIs for prediction, brands, products, and analytics
- Easy integration with dashboards, extensions, or third-party tools

### 5. Scalable & Secure Design
- Modular ML pipeline
- Database-backed analytics
- Environment-based configuration
- Designed for future authentication & automation

## 🧠 Machine Learning Highlights
### Model: Logistic Regression (Optimized)
### Vectorizers:
- TF-IDF (unigrams + bigrams)
- TF-IDF (unigrams)
- Count Vectorizer
- Hashing Vectorizer
### Feature Space: ~11,000 combined features
### Dataset: Large-scale labeled review dataset (Kaggle + curated sources)
### Metrics:
- Accuracy: 90.19%
- Precision: 90.53%
- Recall: 89.91%
- F1-Score: 90.22%

## 🛠️ Technology Stack

### Backend
***Python**
***Flask / FastAPI**
***SQLAlchemy**
***SQLite** (PostgreSQL-ready)
***REST APIs**

### Machine Learning
***scikit-learn**
***NLTK / spaCy**
***Pandas, NumPy**
***Matplotlib / Seaborn**
***Joblib** (model serialization)

### Frontend / Dashboard
***Streamlit**
***Plotly** (interactive charts)
***Requests / Axios**

### Automation (Planned)
***Selenium / BeautifulSoup**
***APScheduler**
***Email Services**

## 📁 Project Structure

```
reviewguard/
│
├── backend/
│   │
│   ├── app.py                    # Main Flask/FastAPI entry point
│   │
│   ├── config/
│   │   ├── settings.py           # Env vars, constants
│   │   └── __init__.py
│   │
│   ├── database/
│   │   ├── init_db.py
│   │   ├── setup_db.py
│   │   ├── models.py             # SQLAlchemy models
│   │   └── reviewguard.db
│   │
│   ├── ml/
│   │   ├── build_pipeline.py
│   │   ├── run_model.py
│   │   ├── pipeline.pkl
│   │   ├── best_model_final_90.pkl
│   │   ├── tfidf1_vectorizer.pkl
│   │   ├── tfidf2_vectorizer.pkl
│   │   ├── count_vectorizer.pkl
│   │   └── hashing_vectorizer.pkl
│   │
│   ├── scrapers/
│   │   ├── scraper_amazon.py
│   │   ├── scraper_flipkart.py
│   │   ├── scraper_meesho.py
│   │   ├── scraper_serpapi.py
│   │   └── scraper_api.py
│   │
│   ├── services/
│   │   ├── review_pipeline.py    # Review → ML → DB flow
│   │   ├── product_fetcher.py
│   │   └── auth.py
│   │
│   ├── requirements.txt
│   └── __init__.py
│
├── frontend/
│   ├── index.html
│   └── (future React / Streamlit UI)
│
├── README.md
└── .gitignore

```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.9+
- pip / virtualenv
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/atal887/Reviewguard.git
cd ReviewGuard
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   
venv\Scripts\activate      
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Backend API
```bash
python extended_app.py
```
- **Backend**: http://localhost:5001

### 5. Run Dashboard
```bash
streamlit run dashboard.py
```
- **Frontend**: http://localhost:850

## 🔧 API Endpoints

### Misc
- `GET /api/health` -  Server Health check

### Image Processing
- `POST /api/prompt/generate ` — Upload image & generate prompt

## 🎨 User Interface

- Clean & modern design
- Drag & drop file uploading (optional)
- Image preview container
- Results displayed with styled formatting
- Mobile-responsive layout

## 🔒 Privacy & Security

- Images processed temporarily (no storage)
- Local-only environment variables
- No sensitive data logged
- CORS-protected backend

## 🚀 Future Enhancements

- Multi-image prompt generation
- Downloadable result summaries
- User authentication
- Advanced AI models for deeper visual analysis
- Dark/light mode

## 📄 License

This project is licensed under the MIT License.

---

**Transform images into ideas instantly.**