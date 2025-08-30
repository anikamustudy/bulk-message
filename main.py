# import os
# from datetime import datetime, timedelta
# from config import (
#     DATA_DIR, LOG_FILE, FAILED_LOG_DIR, N_CLUSTERS,
#     MIN_GAP_SECONDS, DAILY_CAP, START_DELAY_SECONDS,
#     CLASS_TO_CLUSTERS, CHROME_USER_DATA_DIR, CHROME_PROFILE_DIR,
#     XPATH_INPUT, XPATH_SEND_BUTTON, XPATH_ATTACH, XPATH_FILE_INPUT,
#     XPATH_CAPTION, XPATH_SEND_MEDIA
# )
# from utils.io_utils import read_contacts, read_messages, read_training_messages, read_contact_meta
# from utils.logger import ensure_log_exists, is_already_sent, log_sent, get_failed_log_path, log_failed
# from ml.classification import train_message_classifier, predict_class
# from ml.clustering import cluster_contacts
# from scheduling.scheduler import MessageJob, GreedyScheduler
# from whatsapp.web import WhatsAppClient

# # ====== Load data ======
# contacts_csv = os.path.join(DATA_DIR, "contacts.csv")
# messages_csv = os.path.join(DATA_DIR, "messages_to_send.csv")
# train_msg_csv = os.path.join(DATA_DIR, "training", "message_training.csv")
# contact_meta_csv = os.path.join(DATA_DIR, "training", "contact_meta.csv")

# contacts_df = read_contacts(contacts_csv)               # phone, name, engagement, last_interaction_days, segment(optional)
# messages_df = read_messages(messages_csv)               # message_id, text, priority, media_path, caption, intended_class(optional)
# train_df = read_training_messages(train_msg_csv)        # text,label
# meta_df = read_contact_meta(contact_meta_csv)           # phone, engagement, last_interaction_days, ...

# # ====== Classification model ======
# print("[ML] Training message classifier (LinearSVC+TF-IDF)...")
# clf = train_message_classifier(train_df)

# # classify each outgoing message (if not provided)
# messages_df["pred_class"] = [
#     row["intended_class"] if isinstance(row.get("intended_class"), str) and row["intended_class"]
#     else predict_class(clf, row["text"])
#     for _, row in messages_df.iterrows()
# ]
# print("[ML] Message classes:", messages_df["pred_class"].value_counts().to_dict())

# # ====== Clustering contacts ======
# # join contacts_df with meta_df using phone
# merged = contacts_df.merge(meta_df, on="phone", how="left")
# print("[ML] Clustering contacts...")
# labels, kmeans, feat = cluster_contacts(merged, n_clusters=N_CLUSTERS)
# contacts_df["cluster"] = labels
# print("[ML] Cluster distribution:", contacts_df["cluster"].value_counts().to_dict())

# # ====== Map classes to clusters ======
# def eligible_clusters_for(cls):
#     return CLASS_TO_CLUSTERS.get(cls, [0,1,2])

# # Build jobs list
# jobs = []
# for _, m in messages_df.iterrows():
#     m_cls = m["pred_class"]
#     target_clusters = set(eligible_clusters_for(m_cls))
#     # send to contacts in those clusters
#     subset = contacts_df[contacts_df["cluster"].isin(target_clusters)]
#     for _, c in subset.iterrows():
#         jobs.append(
#             MessageJob(
#                 phone=c["phone"],
#                 text=m["text"],
#                 media_path=m.get("media_path"),
#                 caption=m.get("caption"),
#                 priority=int(m.get("priority", 1))
#             )
#         )

# print(f"[PLAN] Total jobs prepared: {len(jobs)}")

# # ====== Scheduling ======
# start_time = datetime.now() + timedelta(seconds=START_DELAY_SECONDS)
# scheduler = GreedyScheduler(start_time=start_time, min_gap_seconds=MIN_GAP_SECONDS, daily_cap=DAILY_CAP)
# jobs = scheduler.schedule(jobs)

# # ====== WhatsApp client ======
# client = WhatsAppClient(
#     user_data_dir=CHROME_USER_DATA_DIR,
#     profile_dir=CHROME_PROFILE_DIR,
#     xpath_input=XPATH_INPUT,
#     xpath_send_btn=XPATH_SEND_BUTTON,
#     xpath_attach=XPATH_ATTACH,
#     xpath_file_input=XPATH_FILE_INPUT,
#     xpath_caption=XPATH_CAPTION,
#     xpath_send_media=XPATH_SEND_MEDIA
# )
# client.ensure_whatsapp_open()
# client.wait_login()

# # ====== Logging ======
# ensure_log_exists(LOG_FILE)
# FAILED_LOG = get_failed_log_path(FAILED_LOG_DIR)

# def send_one(job: MessageJob):
#     payload = job.text if not job.media_path else job.media_path
#     if is_already_sent(LOG_FILE, job.phone, payload):
#         print(f"[SKIP] Already sent to {job.phone}")
#         return True

#     ok_text = True
#     ok_media = True

#     if job.text:
#         ok_text = client.send_text(job.phone, job.text)

#     if job.media_path and os.path.exists(str(job.media_path)):
#         ok_media = client.send_media(job.phone, str(job.media_path), caption=job.caption)

#     if ok_text and ok_media:
#         log_sent(LOG_FILE, job.phone, payload)
#         return True
#     else:
#         log_failed(FAILED_LOG, job.phone)
#         return False

# try:
#     print("[RUN] Dispatching scheduled jobs...")
#     scheduler.run_blocking(jobs, send_one)
# finally:
#     print("[CLOSE] Quitting browser...")
#     client.close()




import os
from datetime import datetime, timedelta
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
driver = webdriver.Chrome(ChromeDriverManager().install())
driver_path = ChromeDriverManager().install()
print(os.popen(f'"{driver_path}" --version').read())


from selenium import webdriver

CHROMEDRIVER_PATH = "/home/gyani/Desktop/seminar collection/chromedriver/chromedriver"
driver = webdriver.Chrome(executable_path=CHROMEDRIVER_PATH)
driver.get("https://www.google.com")

from config import (
    DATA_DIR, LOG_FILE, FAILED_LOG_DIR, N_CLUSTERS,
    MIN_GAP_SECONDS, DAILY_CAP, START_DELAY_SECONDS,
    CLASS_TO_CLUSTERS, CHROME_USER_DATA_DIR, CHROME_PROFILE_DIR,
    XPATH_INPUT, XPATH_SEND_BUTTON, XPATH_ATTACH, XPATH_FILE_INPUT,
    XPATH_CAPTION, XPATH_SEND_MEDIA
    
)
from utils.io_utils import read_contacts, read_messages, read_training_messages, read_contact_meta
from utils.logger import ensure_log_exists, is_already_sent, log_sent, get_failed_log_path, log_failed
from ml.classification import train_message_classifier, predict_class
from ml.clustering import cluster_contacts
from scheduling.scheduler import MessageJob, GreedyScheduler
from whatsapp.web import WhatsAppClient

# ====== Load data ======
contacts_csv = os.path.join(DATA_DIR, "contacts.csv")
messages_csv = os.path.join(DATA_DIR, "messages_to_send.csv")
train_msg_csv = os.path.join(DATA_DIR, "training", "message_training.csv")
contact_meta_csv = os.path.join(DATA_DIR, "training", "contact_meta.csv")

contacts_df = read_contacts(contacts_csv)               # phone, name, engagement, last_interaction_days, segment(optional)
messages_df = read_messages(messages_csv)               # message_id, text, priority, media_path, caption, intended_class(optional)
train_df = read_training_messages(train_msg_csv)        # text,label
meta_df = read_contact_meta(contact_meta_csv)           # phone, engagement, last_interaction_days, ...

# Ensure 'phone' columns are strings before merging
contacts_df['phone'] = contacts_df['phone'].astype(str)
meta_df['phone'] = meta_df['phone'].astype(str)

# Debug: Print columns to verify
print("contacts_df columns:", contacts_df.columns.tolist())
print("meta_df columns:", meta_df.columns.tolist())

# Merge and handle duplicate columns
merged = contacts_df.merge(meta_df, on="phone", how="left", suffixes=('_orig', '_meta'))
print("merged columns:", merged.columns.tolist())

# Prioritize meta_df values for engagement and last_interaction_days, fill NaN with 0
merged['engagement'] = merged['engagement_meta'].fillna(merged['engagement_orig']).fillna(0).astype(float)
merged['last_interaction_days'] = merged['last_interaction_days_meta'].fillna(merged['last_interaction_days_orig']).fillna(0).astype(float)

# Drop the original columns if no longer needed
merged = merged.drop(columns=['engagement_orig', 'last_interaction_days_orig', 'name_orig', 'segment_orig'])

# ====== Classification model ======
print("[ML] Training message classifier (LinearSVC+TF-IDF)...")
clf = train_message_classifier(train_df)

# classify each outgoing message (if not provided)
messages_df["pred_class"] = [
    row["intended_class"] if isinstance(row.get("intended_class"), str) and row["intended_class"]
    else predict_class(clf, row["text"])
    for _, row in messages_df.iterrows()
]
print("[ML] Message classes:", messages_df["pred_class"].value_counts().to_dict())

# ====== Clustering contacts ======
print("[ML] Clustering contacts...")
labels, kmeans, feat = cluster_contacts(merged, n_clusters=N_CLUSTERS)
contacts_df["cluster"] = labels
print("[ML] Cluster distribution:", contacts_df["cluster"].value_counts().to_dict())

# ====== Map classes to clusters ======
def eligible_clusters_for(cls):
    return CLASS_TO_CLUSTERS.get(cls, [0, 1, 2])

# Build jobs list
jobs = []
for _, m in messages_df.iterrows():
    m_cls = m["pred_class"]
    target_clusters = set(eligible_clusters_for(m_cls))
    # send to contacts in those clusters
    subset = contacts_df[contacts_df["cluster"].isin(target_clusters)]
    for _, c in subset.iterrows():
        jobs.append(
            MessageJob(
                phone=c["phone"],
                text=m["text"],
                media_path=m.get("media_path"),
                caption=m.get("caption"),
                priority=int(m.get("priority", 1))
            )
        )
        

print(f"[PLAN] Total jobs prepared: {len(jobs)}")

# ====== Scheduling ======
start_time = datetime.now() + timedelta(seconds=START_DELAY_SECONDS)
scheduler = GreedyScheduler(start_time=start_time, min_gap_seconds=MIN_GAP_SECONDS, daily_cap=DAILY_CAP)
jobs = scheduler.schedule(jobs)

# ====== WhatsApp client ======
client = WhatsAppClient(
    user_data_dir=CHROME_USER_DATA_DIR,
    profile_dir=CHROME_PROFILE_DIR,
    xpath_input=XPATH_INPUT,
    xpath_send_btn=XPATH_SEND_BUTTON,
    xpath_attach=XPATH_ATTACH,
    xpath_file_input=XPATH_FILE_INPUT,
    xpath_caption=XPATH_CAPTION,
    xpath_send_media=XPATH_SEND_MEDIA
)
client.ensure_whatsapp_open()
client.wait_login()

# ====== Logging ======
ensure_log_exists(LOG_FILE)
FAILED_LOG = get_failed_log_path(FAILED_LOG_DIR)

def send_one(job: MessageJob):
    payload = job.text if not job.media_path else job.media_path
    if is_already_sent(LOG_FILE, job.phone, payload):
        print(f"[SKIP] Already sent to {job.phone}")
        return True

    ok_text = True
    ok_media = True

    if job.text:
        ok_text = client.send_text(job.phone, job.text)

    if job.media_path and os.path.exists(str(job.media_path)):
        ok_media = client.send_media(job.phone, str(job.media_path), caption=job.caption)

    if ok_text and ok_media:
        log_sent(LOG_FILE, job.phone, payload)
        return True
    else:
        log_failed(FAILED_LOG, job.phone)
        return False

try:
    print("[RUN] Dispatching scheduled jobs...")
    scheduler.run_blocking(jobs, send_one)
finally:
    print("[CLOSE] Quitting browser...")
    client.close()