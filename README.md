# Behavioral Insights Engine for Customer Feedback

An AI/NLP-powered customer analytics solution that transforms unstructured customer feedback into actionable business insights through sentiment analysis, topic clustering, behavioral metrics, customer segmentation, and personalized business recommendations.

## Project Overview

Consumer electronics companies receive large volumes of customer feedback through surveys and reviews. However, analyzing unstructured feedback manually is time-consuming and makes it difficult to identify customer dissatisfaction, recurring problems, and improvement priorities.

The Behavioral Insights Engine addresses this challenge by combining Natural Language Processing, machine learning techniques, and behavioral analytics to convert customer feedback into structured insights and actionable recommendations.

## Key Objectives

- Analyze structured and unstructured customer feedback.
- Extract customer sentiment and emotional signals using NLP.
- Identify recurring customer complaints and feedback themes.
- Quantify customer frustration, improvement urgency, and brand risk.
- Segment customers based on behavioral characteristics.
- Generate actionable business recommendations.
- Visualize insights through an interactive dashboard.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| NLP | NLTK, spaCy |
| Sentiment Analysis | VADER |
| Text Vectorization | TF-IDF |
| Machine Learning | Scikit-learn, K-Means |
| Database | PostgreSQL |
| Dashboard | Streamlit |
| Visualization | Plotly |

## Project Workflow

1. **Data Collection:** Customer survey responses containing demographics, product usage, ratings, complaints, and suggestions.

2. **Database Management:** PostgreSQL used to store raw, cleaned, and processed customer data.

3. **Data Cleaning:** Removed duplicates, standardized categorical variables, and cleaned textual responses.

4. **NLP Preprocessing:** Applied tokenization, stopword removal, and lemmatization using NLTK and spaCy.

5. **Sentiment Analysis:** Used VADER to classify customer feedback into positive, neutral, and negative sentiment categories.

6. **Topic Clustering:** Applied TF-IDF vectorization and K-Means clustering to identify recurring themes in customer complaints.

7. **Behavioral Metrics:** Developed three metrics to quantify customer experience and business risk.

8. **Customer Segmentation:** Implemented rule-based segmentation to categorize customers according to behavioral risk and urgency.

9. **Recommendation Engine:** Mapped customer segments to relevant business actions.

10. **Dashboard Development:** Built an interactive Streamlit dashboard to visualize customer segments, behavioral metrics, and recommended actions.

## Key Behavioral Metrics

### 1. Consumer Frustration Index (CFI)
Measures customer dissatisfaction based on negative sentiment.

### 2. Improvement Priority Score (IPS)
Combines customer sentiment and ratings to determine the urgency of addressing customer issues.

### 3. Brand Risk Indicator (BRI)
Identifies customers with strong dissatisfaction and low product ratings who may pose a potential brand reputation risk.

## Customer Segmentation

The solution categorizes customers into five segments:

- **High Risk:** Customers requiring immediate escalation.
- **Critical:** Customers requiring urgent product or service improvements.
- **Unsatisfied:** Customers who may benefit from targeted retention initiatives.
- **Neutral / Watchlist:** Customers requiring continued monitoring.
- **Satisfied / Low Concern:** Customers suitable for loyalty and upselling opportunities.

## Business Recommendations

The recommendation engine maps each customer segment to a relevant business action, including:

- Customer support escalation and service recovery.
- Product improvement prioritization.
- Targeted retention offers.
- Customer monitoring and additional feedback collection.
- Loyalty program enrollment and cross-selling opportunities.

## Dashboard

The Streamlit dashboard provides:

- Total customer count.
- Average customer frustration.
- Average improvement priority.
- High-risk customer count.
- Customer segment distribution.
- Frustration versus improvement priority analysis.
- Recommended customer actions.

<!-- Add dashboard screenshots here once available -->

## Repository Structure

```text
behavioral-insights-engine/
│
├── README.md
├── notebooks/
├── app/
├── docs/
├── screenshots/
├── sql/
├── requirements.txt
├── .gitignore
└── .env.example
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/behavioral-insights-engine.git
cd behavioral-insights-engine
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE behavioral_insights;
```

Configure your database credentials using environment variables. Refer to `.env.example` for the required configuration.

Create the required database tables and load the prepared sample data before running the dashboard.

### 4. Run the dashboard

```bash
streamlit run app/behavioral_insights_dashboard.py
```

## Project Scope and Limitations

- Customer segmentation and business recommendations use rule-based logic for transparency and interpretability.
- Topic identification uses TF-IDF and K-Means clustering.
- The solution focuses on survey-based customer feedback.
- Real-time data streaming, automated CRM execution, predictive churn modeling, and deep learning-based recommendation systems are outside the project scope.

## Future Enhancements

- Integrate real-time customer feedback.
- Explore advanced transformer-based sentiment analysis.
- Develop predictive customer churn models.
- Integrate automated CRM workflows.
- Improve recommendation strategies using historical customer outcomes.

## Author

**Movva Jayaram**

GitHub: [jayarammovva9](https://github.com/jayarammovva9)

