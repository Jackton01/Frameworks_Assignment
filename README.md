# Frameworks_Assignment

This project explores the **CORD-19 dataset** (metadata.csv) and builds a simple Streamlit application to visualize insights.

## 📊 Tasks Completed
- Loaded and explored metadata.csv
- Cleaned missing values
- Converted publish_time to datetime
- Extracted publication year
- Created abstract word count column
- Performed basic analysis:
  - Publications per year
  - Top journals
  - Word cloud of paper titles
- Built an interactive Streamlit app

## 🚀 Tools Used
- Python 3.7+
- Pandas
- Matplotlib / Seaborn
- Streamlit
- WordCloud

## 📂 Files
- `analysis.ipynb`: Data exploration & visualization
- `app.py`: Streamlit app
- `requirements.txt`: Dependencies
- `metadata.csv`: Dataset (downloaded from Kaggle)

## 📝 Reflection
- **Challenges**: Handling missing values, large dataset size
- **Learned**: Basic data cleaning, visualization, and interactive app development
- **Next steps**: Expand analysis with NLP on abstracts, add more Streamlit features

## ▶️ Running the App
```bash
pip install -r requirements.txt
streamlit run app.py
```