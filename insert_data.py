
import sqlite3
from batch_predict import run_batch_prediction


def insert_data():

    print("\n=== IRIS FLOWER PREDICTION ===")

    try:
        sepal_length = float(input("Sepal length: "))
        sepal_width = float(input("Sepal width: "))
        petal_length = float(input("Petal length: "))
        petal_width = float(input("Petal width: "))

        conn = sqlite3.connect("predictions.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO input_data (
                sepal_length,
                sepal_width,
                petal_length,
                petal_width
            )
            VALUES (?, ?, ?, ?)
        """, (
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ))

        input_id = cursor.lastrowid

        conn.commit()
        conn.close()

        print("\nRecord inserted successfully!")

        # Predict the newly inserted record
        run_batch_prediction(input_id)

    except ValueError:
        print("\nInvalid input! Please enter numbers.")


if __name__ == "__main__":
    insert_data()
