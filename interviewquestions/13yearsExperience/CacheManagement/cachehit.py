cache = {}

def get_employee(emp_id):

    if emp_id in cache:
        print("Cache HIT")
        return cache[emp_id]

    print("Cache MISS")

    # Simulate database query
    employee = {
        "id": emp_id,
        "name": "Narayana",
        "department": "IT"
    }

    cache[emp_id] = employee

    return employee


print(get_employee(101))
print(get_employee(101))


#TTL

import time

cache = {}

def get_data(key):

    if key in cache:
        value, expiry = cache[key]

#   current time and expire time 2:36 < 2:35
        if time.time() < expiry:
            print("Cache HIT")
            return value

        print("Cache EXPIRED")

    print("Cache MISS")

    value = f"Data for {key}"

    cache[key] = (value, time.time() + 10)

    return value


print(get_data("employee_101"))

time.sleep(11)

print(get_data("employee_101"))

"""

"""