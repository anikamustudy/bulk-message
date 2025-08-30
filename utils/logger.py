import csv, os, datetime

def ensure_log_exists(path):
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Phone Number", "Payload", "Timestamp"])

def is_already_sent(path, phone, payload):
    if not os.path.exists(path):
        return False
    with open(path, "r", encoding="utf-8") as f:
        r = csv.reader(f)
        next(r, None)
        for row in r:
            if row and row[0] == phone and row[1] == payload:
                return True
    return False

def log_sent(path, phone, payload):
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([phone, payload, datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

def get_failed_log_path(dir_):
    ts = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return os.path.join(dir_, f"failed_contacts_{ts}.csv")

def log_failed(failed_path, phone):
    new = not os.path.exists(failed_path)
    with open(failed_path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["Phone Number", "Timestamp"])
        w.writerow([phone, datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
