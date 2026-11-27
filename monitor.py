import json
import time
import urllib.request

from datetime import datetime
from collections import Counter

URL = "http://localhost:8080/health"

total = 0
successful = 0
failed = 0

environments = Counter()

print("Blue-Green Deployment monitoring")
print(f"URL: {URL}")
print("Press Ctrl+C to stop\n")

try:
    while True:
        total += 1

        timestamp = datetime.now().strftime(
            "%H:%M:%S.%f"
        )[:-3]

        try:
            with urllib.request.urlopen(
                URL, timeout=2
            ) as response:

                status = response.status
                data = json.loads(response.read())

                environment = data["environment"]
                version = data["version"]

                if (
                    status == 200
                    and data["status"] == "ok"
                    and environment in ("blue", "green")
                ):
                    successful += 1
                    environments[environment] += 1
                    print(
                        f"{timestamp} | "
                        f"HTTP {status} | "
                        f"{environment.upper()} | "
                        f"version {version}"
                    )
                else:
                    failed += 1
                    print(f"{timestamp} | INVALID RESPONSE")

        except Exception as error:
            failed += 1
            print(f"{timestamp} | ERROR | {error}")

        time.sleep(0.15)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")

finally:
    print("\n========== RESULTS ==========")
    print(f"Total requests: {total}")
    print(f"Successful:     {successful}")
    print(f"Failed:         {failed}")
    print(f"Blue requests:  {environments['blue']}")
    print(f"Green requests: {environments['green']}")

    if total > 0:
        availability = successful / total * 100
        print(f"Availability:   {availability:.2f}%")

    print("=============================")
