# 🦊 Aesop's Fables: Text Mining & Exploratory Data Analysis (EDA)

This project scrapes **Aesop's Fables** from [Project Gutenberg](https://www.gutenberg.org/cache/epub/28/pg28.txt), 
stores them in a **SQLite database**, and performs **Exploratory Data Analysis (EDA)** to uncover patterns 
in story length, language usage, and recurring animal characters.

The goal is to showcase **data wrangling, text analysis, and visualization skills** in a clean, 
portfolio-ready project.

---

## 📂 Project Structure
Aesop/
│
├─ data/
│ └─ aesop_fables.db # SQLite database of fables + metadata
│
├─ notebooks/
│ └─ 01_EDA_AesopsFables.ipynb # Main EDA & text analysis notebook
│
├─ scripts/
│ ├─ scrape_fables.py # Script to scrape and parse fables
│ └─ analyze_fables.py # (Optional) Script version of analysis
│
├─ visuals/
│ ├─ fable_length_histogram.png
│ ├─ wordcloud.png
│ └─ top_animals_barplot.png
│
└─ README.md # Project overview & findings

---

## 🗂 Data Pipeline

1. **Scraping & Parsing**
   - Fables downloaded from Project Gutenberg
   - Each fable parsed into:
     - `title`
     - `text`
     - `word_count`
     - `sentence_count`
     - `reading_time_minutes`
2. **Storage**
   - Data stored in `aesop_fables.db` (SQLite)
   - Each fable also available as individual JSON file (optional)
3. **Analysis**
   - Loaded into **pandas** for EDA
   - Visualizations with **matplotlib**, **seaborn**, **wordcloud**

---

## 📊 Example Analysis & Visuals

### 1️⃣ Distribution of Fable Lengths
Most fables are **under 150 words** and can be read in **under 1 minute**.

![Fable Length Histogram](visuals/fable_length_histogram.png)

---

### 2️⃣ Word Cloud of Most Common Words
Foxes, wolves, lions, and dogs dominate the allegories.

![Word Cloud](visuals/wordcloud.png)

---

### 3️⃣ Animal Mentions in Fables
Foxes are the most popular characters in the collection.

![Top Animals](visuals/top_animals_barplot.png)

---

## 🔑 Key Insights

- **90% of fables** are under 200 words and very quick to read.  
- **Foxes** appear in more fables than any other animal.  
- The language is simple and dominated by **animal-related nouns**.

---

## ⚡ Skills Demonstrated

- **Python data wrangling** (pandas, SQLite)  
- **Text preprocessing** (regex, tokenization, stopword removal)  
- **Exploratory data analysis & visualization**  
- **Word cloud and keyword frequency analysis**  
- **Portfolio-focused project structure and storytelling**  

---

## 🚀 How to Run

1. Clone this repo:

```bash
git clone https://github.com/yourusername/aesop-fables-analysis.git
cd aesop-fables-analysis
```

2. Environment Setup:

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```
3. Open the EDA notebook:

```bash
jupyter notebook notebooks/01_EDA_AesopsFables.ipynb
```

4. (Optional) Rebuild the database:

```bash
python scripts/scrape_fables.py
```

---

##📌 Next Steps
Add moral/theme classification to each fable

Build a Streamlit dashboard to make fables searchable & interactive

Explore bigram/trigram phrases and sentiment analysis