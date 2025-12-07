
https://www.kaggle.com/datasets/vivek468/superstore-dataset-final/data
Goals:Profit prediction Using Machine Learning

This dataset contains Superstore sales data of transactions including:

Order details (ID, Date, Ship Mode, Ship Date)
Customer info (ID,Name, Segment,Country, City,State,Postal Code,Region)
Product info (Category, Sub-Category, Name)
Financial metrics (Sales, Profit, Quantity, Discount)

Metadata
Row ID => Unique ID for each row.
Order ID => Unique Order ID for each Customer.
Order Date => Order Date of the product.
Ship Date => Shipping Date of the Product.
Ship Mode=> Shipping Mode specified by the Customer.
Customer ID => Unique ID to identify each Customer.
Customer Name => Name of the Customer.
Segment => The segment where the Customer belongs.
Country => Country of residence of the Customer.
City => City of residence of of the Customer.
State => State of residence of the Customer.
Postal Code => Postal Code of every Customer.
Region => Region where the Customer belong.
Product ID => Unique ID of the Product.
Category => Category of the product ordered.
Sub-Category => Sub-Category of the product ordered.
Product Name => Name of the Product
Sales => Sales of the Product.
Quantity => Quantity of the Product.
Discount => Discount provided.
Profit => Profit/Loss incurred.



Overview

This project provides a comprehensive end-to-end Machine Learning solution for predicting the profit of individual sales transactions using the Superstore dataset. The goal is to estimate the expected profitability based on features such as product category, sales amount, discount, and shipping mode.

The solution follows a robust, professional workflow built with scikit-learn Pipelines and is deployed through a user-friendly Gradio web interface.



Project Highlights

Target Transformation: Profit is heavily skewed; the target variable is transformed using PowerTransformer to stabilize model performance.

Pipeline Architecture: Implements a full ColumnTransformer and Pipeline structure to prevent Data Leakage during cross-validation and ensure reproducible preprocessing.

Model Comparison: Build multiple regression models (Linear Regression, Decision Tree, XGBoost, SVR) to select the optimal predictor.

Deployment: The best-performing model (XGBoost) is persisted and deployed locally via a user-friendly Gradio interface.

Project Structure
The repository is organized following a standard Machine Learning project structure:

.
├── data/
│   ├── Superstore_Clean_Dataset.parquet    # Cleaned data
│   └── Superstore_FeaturesEngineering_Dataset.parquet # Data with new features
├── models/
│   ├── fitted_pt_y.joblib                  # Fitted target transformer
│   └── best_xgboost_profit_predictor.jobib # Final trained pipeline
├── notebooks/
│   ├── 01_datacleaning.ipynb               # Data import, cleaning, and type correction
│   ├── 02_EDA.ipynb                        # Exploratory Data Analysis & visualization
│   ├── 03_featuresEngineering.ipynb        # Feature creation and selection
│   ├── 04_build_models_piplines.ipynb      # Training, CV, Hyperparameter Tuning (Core)
│   └── 05_gradio_interface.ipynb           # Model loading and web deployment
├── utils/
│   └── data_loader.py                      # Reusable functions for loading/saving data
└── README.md

Workflow
Run the Jupyter Notebooks sequentially to replicate the analysis and model training.