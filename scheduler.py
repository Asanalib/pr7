
from apscheduler.schedulers.blocking import BlockingScheduler
from batch_predict import run_batch_prediction

scheduler = BlockingScheduler()

# Check for unprocessed records every 5 minutes
scheduler.add_job(
    run_batch_prediction,
    trigger="interval",
    minutes=5,
    id="batch_prediction",
    max_instances=1,
    coalesce=True
)

print("=== BATCH PREDICTION SCHEDULER ===")
print("Scheduler started!")
print("Checking for new records every 5 minutes.")

# Process any pending records when starting
run_batch_prediction()

# Keep scheduler running
scheduler.start()
