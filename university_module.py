"""Module for university student career prediction.

Loads dataset, encodes categorical features, trains a classifier, and
predicts a career path based on user input.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier


def run():
    print("\n-- University Student Guidance --")
    df = pd.read_csv("university_career_data.csv")

    # one-hot encode categorical predictors; keep CGPA as-is
    df = pd.get_dummies(df, columns=["Skills", "Interest", "Experience_Level"], prefix_sep="=")

    # target encoder remains for inverse transform
    le_career = LabelEncoder()
    df["Career_enc"] = le_career.fit_transform(df["Career"])

    # prepare feature matrix
    feature_cols = [c for c in df.columns if c not in ("Career", "Career_enc")]
    X = df[feature_cols]
    y = df["Career_enc"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # try a stronger model than simple tree
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    acc = model.score(X_test, y_test)
    print(f"Model trained. Accuracy on test set: {acc:.2f}")
    # evaluate how limiting output space affects accuracy
    top_careers = df['Career'].value_counts().nlargest(10).index
    subset = df[df['Career'].isin(top_careers)].copy()
    if len(subset) > 0:
        Xsub = subset[feature_cols]
        ysub = le_career.transform(subset['Career'])
        Xsub_train, Xsub_test, ysub_train, ysub_test = train_test_split(
            Xsub, ysub, test_size=0.2, random_state=42)
        acc_top = model.score(Xsub_test, ysub_test)
        print(f"Accuracy when restricted to top 10 careers ({len(top_careers)} classes): {acc_top:.2f}")
    print("Note: the full dataset contains many career categories which makes "
          "accuracies lower; grouping or limiting categories can raise performance.")

    # user input
    skill = input("Enter your primary skill: ")
    interest = input("Enter your interest area: ")
    exp = input("Enter experience level (Beginner/Intermediate/Advanced/Expert): ")
    cgpa_str = input("Enter your CGPA: ")
    try:
        cgpa = float(cgpa_str)
    except ValueError:
        cgpa = 0.0

    # build input vector using same one-hot columns
    sample = _build_input_vector(skill, interest, exp, cgpa, feature_cols)
    pred_enc = model.predict([sample])[0]
    pred_career = le_career.inverse_transform([pred_enc])[0]

    print(f"\nPredicted career path: {pred_career}")




def _build_input_vector(skill, interest, exp, cgpa, feature_cols):
    """Create a feature vector for a single observation.

    Unseen categorical values simply leave all corresponding dummy columns at
    zero (the model has not seen them).
    """
    vec = {col: 0 for col in feature_cols}
    # CGPA is numeric
    vec["CGPA"] = cgpa

    key = f"Skills={skill}"
    if key in vec:
        vec[key] = 1
    key = f"Interest={interest}"
    if key in vec:
        vec[key] = 1
    key = f"Experience_Level={exp}"
    if key in vec:
        vec[key] = 1

    # return as list in feature_cols order
    return [vec[col] for col in feature_cols]
