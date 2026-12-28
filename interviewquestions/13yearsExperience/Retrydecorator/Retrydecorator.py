
import time
from functools import wraps


def retry(max_retries=3, delay=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_retries + 1):
                try:
                    print(f"Attempt {attempt}")
                    result = func(*args, **kwargs)
                    print("Execution successful")
                    return result
                except Exception as exc:
                    print(f"Execution failed: {exc}")
                    if attempt == max_retries:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


@retry(max_retries=3, delay=2)
def call_api():

    print("Calling external API")

    raise ConnectionError("API unavailable")


call_api()
