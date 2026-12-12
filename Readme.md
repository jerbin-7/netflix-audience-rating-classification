# Netflix Audience Rating Classification 🎬

## Project Overview

This project uses Machine Learning to predict the audience rating category of Netflix movies and TV shows based on their content details.

The model analyzes information such as content type, director, country, genre, and release year to predict rating categories like TV-MA, TV-14, PG-13, R, and others.

## Objectives

- Analyze Netflix audience rating categories.
- Prepare and preprocess the dataset.
- Train multiple classification models.
- Compare model performance.
- Perform hyperparameter tuning.
- Build an interactive Streamlit application.

## Dataset

The project uses a Netflix Movies and TV Shows dataset.

**Dataset details:**
- 8,790 records
- 10 original columns
- 14 audience rating categories

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Models

Three model configurations were evaluated:

| Model | Test Accuracy |
|---|---:|
| Decision Tree | 42.26% |
| Random Forest | 50.68% |
| Tuned Random Forest | 45.56% |

The original Random Forest model achieved the best test accuracy of **50.68%**.

Hyperparameter tuning was performed using RandomizedSearchCV with weighted F1 scoring. It did not improve the test performance.

## Features

- Multi-class audience rating prediction
- Model comparison
- Hyperparameter tuning
- Interactive Streamlit interface
- Prediction using content details

## Project Structure

```text
Netflix_Audience_Rating_Classification/
│
├── Dataset.csv
├── audience_rating_classification.ipynb
├── audience_rating_model.pkl
├── rating_categories.pkl
├── app.py
├── requirements.txt
└── README.md
```

## How to Run the Project

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd Netflix_Audience_Rating_Classification
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

## Application

The Streamlit application allows users to enter:
- Content Type
- Director
- Country
- Genre / Category
- Release Year

The application then predicts the audience rating category.

## Limitations

The model achieved 50.68% test accuracy. The dataset contains imbalanced rating categories, including categories with very few examples. Therefore, predictions may not always be correct.

## Conclusion

This project demonstrates the use of Machine Learning classification algorithms for predicting Netflix audience rating categories. It also provides practical experience in data preprocessing, model training, evaluation, hyperparameter tuning, and Streamlit application development.

---

**Project Type:** Machine Learning Internship Task 3  
**Domain:** Data Science and Machine Learning
