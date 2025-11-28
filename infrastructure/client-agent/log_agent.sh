#!/bin/bash

# --- CONFIGURATION ---
API_URL="http://127.0.0.1:8000/api/v1/logs/ingest/"
# PASTE YOUR API KEY BELOW inside the quotes
API_KEY="62ca189e-1cd7-41ab-aacb-4ccbe79ea967" 
WATCH_FILE="app_server.log"

echo "Starting Log Agent..."
echo "Watching file: $WATCH_FILE"
echo "Target API: $API_URL"

# 'tail -F' follows the file by name, retry even if file is rotated/deleted (standard for logs)
tail -F "$WATCH_FILE" | while read -r line ; do
    
    # Simple parsing logic (we assume the Python generator format here)
    # Format: [Timestamp] [LEVEL] [SOURCE] Message
    
    # Extract Level (between 2nd pair of brackets)
    LEVEL=$(echo "$line" | awk -F'[][]' '{print $4}')
    
    # Extract Source (between 3rd pair of brackets)
    SOURCE=$(echo "$line" | awk -F'[][]' '{print $6}')
    
    # Extract Message (everything after the brackets)
    # This sed command removes the first 3 bracket groups to leave the message
    MESSAGE=$(echo "$line" | sed -E 's/^\[.*\] \[.*\] \[.*\] //')

    # Construct JSON payload
    # We use a simple format string. In production, use 'jq' for safety.
    JSON_DATA=$(cat <<EOF
{
    "level": "$LEVEL",
    "source": "$SOURCE",
    "message": "$MESSAGE"
}
EOF
)

    # Send to Django API
    # -s = Silent (hide progress bar)
    # -o /dev/null = Hide response body (we only care about status code)
    # -w = Write out the HTTP status code at the end
    HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" -X POST "$API_URL" \
        -H "Content-Type: application/json" \
        -H "X-Server-Key: $API_KEY" \
        -d "$JSON_DATA")

    if [ "$HTTP_STATUS" -eq 201 ]; then
        echo "[SUCCESS] Sent: $MESSAGE"
    else
        echo "[ERROR $HTTP_STATUS] Failed to send log."
    fi

done
