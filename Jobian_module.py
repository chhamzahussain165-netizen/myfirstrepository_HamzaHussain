"""Module for job professional career path prediction.

Loads jobian_data.csv, encodes categorical features, trains a model, and
generates a suggestion based on user profile.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier


def run():
    print("\n-- Job Professional Guidance --")
    df = pd.read_csv("jobian_data.csv")

    # one-hot encode categorical predictors
    df = pd.get_dummies(df, columns=["Current_Field", "Skills", "Interest"], prefix_sep="=")

    le_role = LabelEncoder()
    df["Role_enc"] = le_role.fit_transform(df["Suggested_Role"])

    feature_cols = [c for c in df.columns if c not in ("Suggested_Role", "Role_enc")]
    X = df[feature_cols]
    y = df["Role_enc"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # we scale numeric feature for kNN and also try random forest as fallback
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    model_knn = KNeighborsClassifier(n_neighbors=5)
    model_knn.fit(X_train_scaled, y_train)
    acc_knn = model_knn.score(X_test_scaled, y_test)

    model_rf = RandomForestClassifier(n_estimators=100, random_state=42)
    model_rf.fit(X_train, y_train)
    acc_rf = model_rf.score(X_test, y_test)

    # choose best
    if acc_rf >= acc_knn:
        model = model_rf
        acc = acc_rf
        print(f"Using RandomForest model (accuracy: {acc:.2f})")
    else:
        model = model_knn
        acc = acc_knn
        print(f"Using KNN model (accuracy: {acc:.2f})")

    print(f"Model trained. Accuracy: {acc:.2f}")

    # get user input
    field = input("Enter your current field: ")
    skills = input("Enter your primary skills: ")
    exp_str = input("Enter years of experience: ")
    interest = input("Enter your interest area: ")
    try:
        exp = float(exp_str)
    except ValueError:
        exp = 0.0

    sample = _build_input(field, skills, interest, exp, feature_cols)
    pred_enc = model.predict([sample])[0]
    pred_role = le_role.inverse_transform([pred_enc])[0]

    print(f"\nSuggested career growth role: {pred_role}")




def _build_input(field, skills, interest, exp, feature_cols):
    """Construct feature vector from user responses."""
    vec = {col: 0 for col in feature_cols}
    vec["Experience_Years"] = exp

    key = f"Current_Field={field}"
    if key in vec:
        vec[key] = 1
    key = f"Skills={skills}"
    if key in vec:
        vec[key] = 1
    key = f"Interest={interest}"
    if key in vec:
        vec[key] = 1

    return [vec[col] for col in feature_cols]
