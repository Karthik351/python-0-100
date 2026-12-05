# Day 3 - Exercise 4: While Loops & Retries
# Goal: Retry a simulated health check up to `max_attempts` times.

responses = ["503", "503", "200", "200"]
max_attempts = 5
attempt = 0

# TODO:
# 1. Use a `while` loop that runs while `attempt < max_attempts`.
# 2. Grab `status = responses[attempt]`.
# 3. Print: f"Attempt {attempt + 1}: status {status}"
# 4. If `status == "200"`, print "Service is healthy!" and `break` out of the loop.
# 5. Increment `attempt` by 1.
# 6. If all attempts fail (hint: `else:` on the `while` loop, or check `attempt == max_attempts`),
#    print "Service failed after max attempts."

while attempt < max_attempts:
    status = responses[attempt]
    print(f"Attempt {attempt+1}: status {status}")
    if status == "200":
        print(f"Service is healthy!")
        break
    attempt += 1
else:
    print(f"Service failed after max attempts.")

