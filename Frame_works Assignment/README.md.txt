# CORD-19 Research Dataset Analysis

This project analyzes the COVID-19 Open Research Dataset (CORD-19) metadata and presents insights using a Streamlit web application.

---

## 📦 How to Set Up

1. **Download the dataset**
   - Visit [CORD-19 on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
   - Download only the file called **metadata.csv**
   - Place it inside this folder:  
     ```
     Frameworks_Assignment/data/metadata.csv
     ```

2. **Install the required Python libraries**
   - Open your terminal (Command Prompt or VS Code Terminal)
   - Run this command:
     ```
     pip install -r requirements.txt
     ```

3. **Run the analysis script**
   - This script will analyze the dataset and create visualizations
   ```
   python analysis_notebook.py
   ```

4. **Launch the Streamlit app**
   - To explore the dataset interactively, run:
   ```
   streamlit run streamlit_app/app.py
   ```

---

## 🧠 What’s Inside

| File | Description |
|------|--------------|
| `analysis_notebook.py` | Python script for data analysis and visualizations |
| `streamlit_app/app.py` | Streamlit web app for interactive data exploration |
| `requirements.txt` | Lists the required Python packages |
| `report.md` | Contains the final written report of findings |
| `README.md` | This file, explaining the entire project |

---

## ✅ Expected Output

When you run the analysis and app:
- You’ll see a **preview of the dataset** in the console or app
- A **bar chart** showing the number of publications per year
- The **chart** will also be saved automatically in a folder called `figures/`
- The **Streamlit web app** will allow you to view the data interactively

