from faker import Faker
import random

fake = Faker()

log_levels = ["INFO", "WARNING", "ERROR"]
status_codes = [200, 201, 301, 400, 401, 403, 404, 500, 502]

with open("server_log.txt", "w") as file:
    for i in range(10):
        timestamp = fake.date_time_this_year()
        level = random.choice(log_levels)
        message = fake.sentence(nb_words=5)
        ip = fake.ipv4()
        status = random.choice(status_codes)

        log_line = f"{timestamp} | {level} | {message} | {ip} | {status}\n"
        file.write(log_line)

print("Fake server_log.txt created successfully")
