
import sqlite3
import pandas as pd
import joblib


def run_batch_prediction(input_id=None):

    print("\n=== BATCH PREDICTION PIPELINE ===")

    conn = sqlite3.connect("predictions.db")

    query = """
        SELECT *
        FROM input_data
        WHERE id NOT IN (
            SELECT input_id FROM predictions
        )
    """

    params = ()

    if input_id is not None:
        query += " AND id = ?"
        params = (input_id,)

    data = pd.read_sql_query(query, conn, params=params)

    if data.empty:
        print("No new data to predict.")
        conn.close()
        return

    print("Records to predict:", len(data))

    X = data[
        [
            "sepal_length",
            "sepal_width",
            "petal_length",
            "petal_width"
        ]
    ]

    model = joblib.load("model.joblib")

    predictions = model.predict(X)

    class_names = {
        0: "setosa",
        1: "versicolor",
        2: "virginica"
    }

    predictions = [
        class_names[int(pred)] for pred in predictions
    ]

    cursor = conn.cursor()

    for i in range(len(data)):
        cursor.execute("""
            INSERT OR IGNORE INTO predictions
            (input_id, prediction)
            VALUES (?, ?)
        """, (
            int(data.iloc[i]["id"]),
            predictions[i]
        ))

    conn.commit()

    print("\n=== PREDICTION RESULTS ===")

    for i in range(len(data)):
        print("Input ID:", int(data.iloc[i]["id"]))
        print("Measurements:", list(X.iloc[i]))
        print("Predicted flower:", predictions[i])
        print("--------------------------")

    conn.close()

    print("Predictions saved successfully!")


if __name__ == "__main__":
    run_batch_prediction()
