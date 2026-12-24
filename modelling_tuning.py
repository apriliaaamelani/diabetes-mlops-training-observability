import mlflow
import mlflow.sklearn
import dagshub
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, confusion_matrix,
    roc_curve, auc
)
import numpy as np


def main():
    # ====== DagsHub Setup ======
    dagshub.init(
        repo_owner="apriliaaamelani",
        repo_name="diabetes-mlflow-tracking",
        mlflow=True
    )

    # ====== Load Dataset ======
    df = pd.read_csv("diabetes_preprocessing.csv")
    X = df.drop("diabetes", axis=1)
    y = df["diabetes"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # ====== Model + Tuning ======
    model = LogisticRegression()

    param_grid = {
        "C": [0.01, 0.1, 1, 10],
        "max_iter": [5000],
        "solver": ["liblinear", "lbfgs"]
    }

    grid = GridSearchCV(
        estimator=model,
        param_grid=param_grid,
        cv=5,
        scoring="accuracy",
        n_jobs=-1
    )

    grid.fit(X_train, y_train)
    best_model = grid.best_estimator_

    # ====== Predictions ======
    y_pred = best_model.predict(X_test)
    y_prob = best_model.predict_proba(X_test)[:, 1]

    # ====== Metrics ======
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    # Extra metrics (tidak ada di autolog)
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    roc_auc = auc(fpr, tpr)

    tn, fp, fn, tp = cm.ravel()
    specificity = tn / (tn + fp)
    sensitivity = tp / (tp + fn)

    # ====== MLflow Logging Online (DagsHub) ======
    with mlflow.start_run():

        # Log params
        mlflow.log_params(grid.best_params_)

        # Log metrics (manual)
        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("precision", prec)
        mlflow.log_metric("recall", rec)
        mlflow.log_metric("f1_score", f1)

        # Extra metrics
        mlflow.log_metric("roc_auc", roc_auc)
        mlflow.log_metric("specificity", specificity)
        mlflow.log_metric("sensitivity", sensitivity)

        # ===== ARTIFAK 1 — Confusion Matrix =====
        plt.figure(figsize=(6, 4))
        sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
        plt.title("Confusion Matrix")
        plt.savefig("confusion_matrix.png")
        plt.close()
        mlflow.log_artifact("confusion_matrix.png")

        # ===== ARTIFAK 2 — ROC Curve =====
        plt.figure(figsize=(6, 4))
        plt.plot(fpr, tpr, label=f"AUC = {roc_auc:.2f}")
        plt.plot([0, 1], [0, 1], linestyle="--")
        plt.xlabel("FPR")
        plt.ylabel("TPR")
        plt.title("ROC Curve")
        plt.savefig("roc_curve.png")
        plt.close()
        mlflow.log_artifact("roc_curve.png")

        # ===== ARTIFAK 3 — Feature Importance =====
        importance = np.abs(best_model.coef_[0])
        plt.figure(figsize=(8, 6))
        sns.barplot(x=X.columns, y=importance)
        plt.title("Feature Importance (LogReg Coefficients)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("feature_importance.png")
        plt.close()
        mlflow.log_artifact("feature_importance.png")

        # ===== ARTIFAK 4 — Classification Report =====
        with open("classification_report.txt", "w") as f:
            f.write(f"Accuracy: {acc}\n")
            f.write(f"Precision: {prec}\n")
            f.write(f"Recall: {rec}\n")
            f.write(f"F1 Score: {f1}\n")
            f.write(f"Sensitivity: {sensitivity}\n")
            f.write(f"Specificity: {specificity}\n")
            f.write(f"ROC AUC: {roc_auc}\n")
        mlflow.log_artifact("classification_report.txt")

        # ===== Log model (format MLflow 2.19) =====
        mlflow.sklearn.log_model(
            sk_model=best_model,
            artifact_path="model"
        )


if __name__ == "__main__":
    main()
