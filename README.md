## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd pr7
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Initialize the database

```bash
python database.py
```

### 4. Start the scheduler

Open a separate terminal:

```bash
python scheduler.py
```

The scheduler automatically checks for unprocessed records every 5 minutes.

### 5. Insert flower measurements

In another terminal:

```bash
python insert_data.py
```

Enter the four Iris flower measurements when prompted.

The system immediately generates a prediction and saves it in the database.

## Database Structure

**input_data**
- id
- sepal_length
- sepal_width
- petal_length
- petal_width

**predictions**
- id
- input_id
- prediction
- prediction_timestamp

## Prediction Classes

The model classifies Iris flowers into three categories:

- Setosa
- Versicolor
- Virginica

## Features

- Database-based input storage
- Pre-trained ML model loading
- Automated batch predictions
- Prediction result storage
- Automatic scheduling every 5 minutes
- Immediate predictions after data insertion
- Duplicate prediction prevention# pr7
