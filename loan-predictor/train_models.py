import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

from preprocess import PREPROCESSED_CSV

# Metric used to choose the model: F1 balances bad loans approved (precision) and good clients rejected (recall)
SELECTION_METRIC = "F1"


def main() -> None:
    df = pd.read_csv(PREPROCESSED_CSV)

    # input_data: the features the model learns from (income, credit score, ...)
    # actual_results: the bank's real decision, which the model must predict (1 = approved, 0 = rejected)
    input_data = df.drop(columns="loan_status")
    actual_results = df["loan_status"]

    # 80% train, 20% test; stratify keeps 62% approved / 38% rejected in both parts, as in the full dataset
    train_input, test_input, train_results, test_results = train_test_split(
        input_data, actual_results, test_size=0.2, stratify=actual_results, random_state=42
    )

    print(f"Train: {len(train_input)} rows, test: {len(test_input)} rows")
    print(f"Approved loans - train: {train_results.mean():.0%}, test: {test_results.mean():.0%}")

    # KNN with k=5; features are scaled first because KNN compares distances.
    # In a pipeline the scaler learns only from the training data, to avoid data leakage: the model must not know
    # anything about the test data, otherwise the test results would be biased.
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
    knn.fit(train_input, train_results)

    # Decision tree with max_depth=4 (at most 4 questions in a row), to limit overfitting and keep the rules readable.
    tree = DecisionTreeClassifier(max_depth=4, random_state=42)
    tree.fit(train_input, train_results)

    models = {"KNN": knn, "Decision tree": tree}

    # Evaluation on the test set
    scores = {}
    for name, model in models.items():
        predictions = model.predict(test_input)

        print(f"\n===== {name}")
        print("Confusion matrix:")
        print(confusion_matrix(test_results, predictions))

        # Precision, recall and F1 for the approved class (pos_label=1)
        scores[name] = {
            "Accuracy": accuracy_score(test_results, predictions),
            "Precision": precision_score(test_results, predictions, pos_label=1),
            "Recall": recall_score(test_results, predictions, pos_label=1),
            "F1": f1_score(test_results, predictions, pos_label=1),
        }

    # Comparison, one row per model. the model with the highest selection metric is chosen
    comparison = pd.DataFrame(scores).T
    print("\n===== Comparison (precision, recall and F1 for the approved class)")
    print(comparison.round(3))

    chosen_model = comparison[SELECTION_METRIC].idxmax()
    print(f"\nChosen model (highest {SELECTION_METRIC}): {chosen_model}")

    # Permutation importance: shuffle one column at a time and measure the drop in the selection metric.
    # Works for both models, so their results can be compared.
    importance = {}
    for name, model in models.items():
        # n_repeats=10: average of 10 shuffles, more stable
        result = permutation_importance(
            model, test_input, test_results, scoring=SELECTION_METRIC.lower(), n_repeats=10, random_state=42
        )
        importance[name] = result.importances_mean

    importance = pd.DataFrame(importance, index=test_input.columns).sort_values(chosen_model, ascending=False)
    print(f"\n===== Feature importance (drop in {SELECTION_METRIC} when the column is shuffled)")
    print(importance.round(3))

    # The questions and thresholds the tree learned
    print("\n===== Decision tree rules")
    print(export_text(tree, feature_names=list(test_input.columns), class_names=["Rejected", "Approved"]))


if __name__ == "__main__":
    main()
