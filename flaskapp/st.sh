#!/bin/bash
gunicorn --bind 127.0.0.1:5000 wsgi:app & APP_PID=$!
sleep 25
echo start client
python3 client.py
APP_CODE=True
sleep 5
echo 
kill -TERM 
echo app code 
exit 
