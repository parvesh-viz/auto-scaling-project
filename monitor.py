import psutil
import time
import os

THRESHOLD = 75

while True:
    cpu = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu}%")

    if cpu > THRESHOLD:
        print("CPU crossed 75%! Triggering GCP VM...")

        os.system("""
        gcloud compute instances create auto-vm \
        --zone=us-central1-c \
        --machine-type=e2-micro \
        --image-family=debian-11 \
        --image-project=debian-cloud
        """)

        break

    time.sleep(2)
