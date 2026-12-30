import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.feature_selection import mutual_info_classif
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEED = 42

numeric = ["age", "balance", "day", "campaign", "pdays", "previous", "contacted_before"]
categorical = ["job", "marital", "education", "default", "housing", "loan",
               "contact", "month", "poutcome"]

metrics = {
    "f1_macro": "f1_macro",
    "roc_auc": "roc_auc",
    "pr_auc": "average_precision",
    "recall_yes": "recall",
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)


def raw_data():
    return pd.read_csv("../data/bank-full.csv", sep=";")


def split_data():
    df = raw_data()
    y = (df["y"] == "yes").astype(int)

    # duration arama bitince belli olur, bu yüzden hedefi sızdırır
    X = df.drop(columns=["y", "duration"])

    # pdays = -1: müşteri daha önce hiç aranmamış
    X["contacted_before"] = (X["pdays"] != -1).astype(int)
    X["pdays"] = X["pdays"].replace(-1, 0)

    return train_test_split(X, y, test_size=0.2, stratify=y, random_state=SEED)


def make_pipeline(model, selector=None):
    preprocess = ColumnTransformer([
        ("numeric", StandardScaler(), numeric),
        ("categorical", OneHotEncoder(drop="if_binary", handle_unknown="ignore",
                                      sparse_output=False), categorical),
    ])
    if selector is None:
        return Pipeline([("preprocess", preprocess), ("model", model)])
    return Pipeline([("preprocess", preprocess), ("select", selector), ("model", model)])


def mi_score(X, y):
    return mutual_info_classif(X, y, random_state=SEED)


def cv_result(pipe, X, y):
    result = cross_validate(pipe, X, y, cv=cv, scoring=metrics, return_train_score=True)
    row = {}
    for name in metrics:
        row[name + "_mean"] = result["test_" + name].mean()
        row[name + "_std"] = result["test_" + name].std()
    row["f1_macro_train"] = result["train_f1_macro"].mean()
    row["fit_time_s"] = result["fit_time"].mean()
    return row
