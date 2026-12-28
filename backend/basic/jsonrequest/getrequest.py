import requests
import json

def get_posts_id():
    try:
        url = "https://jsonplaceholder.typicode.com/posts/1"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        result = {
            "status_code": response.status_code,
            "data": data
        }

        return result

    except requests.exceptions.RequestException as e:
        print("Error occurred:", e)
        return None

    finally:
     print("success")

result = get_posts_id()

if  result:
    print(json.dumps(result, indent=4))


