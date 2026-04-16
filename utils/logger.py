import datetime


def log(message):

    with open("assistant.log", "a") as f:
        time = datetime.datetime.now()
        f.write(f"[{time}] {message}\n")