import time
import random
import datetime

LOG_FILE = "app_server.log"
LEVELS = ['INFO', 'WARNING', 'ERROR', 'DEBUG', 'CRITICAL']
SOURCES = ['nginx', 'auth_service', 'payment_gateway', 'database']

print(f"--- Starting Log Generator ---")
print(f"Writing to: {LOG_FILE}")
print("Press Ctrl+C to stop.")

while True:
    timestamp = datetime.datetime.now().isoformat()
    level = random.choice(LEVELS)
    source = random.choice(SOURCES)
    # Simulate a realistic log message
    msg_id = random.randint(1000, 9999)
    messages = [
        f"User {random.randint(1, 50)} logged in successfully.",
        f"Connection timeout to DB-Shard-{random.randint(1, 5)}",
        f"Payment processed for Transaction TX-{msg_id}",
        "Cache miss on key 'user_session_data'",
        "Disk usage warning: /var/lib/docker is at 85%"
    ]
    message = random.choice(messages)

    log_line = f"[{timestamp}] [{level}] [{source}] {message}\n"
    
    with open(LOG_FILE, "a") as f:
        f.write(log_line)
    
    # Wait between 0.5 and 2 seconds
    time.sleep(random.uniform(0.5, 2.0))
