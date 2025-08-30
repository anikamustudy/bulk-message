import os
import pandas as pd

def read_contacts(contacts_csv):
    """
    contacts.csv columns (example):
      phone,name,engagement,last_interaction_days,segment(optional)
    """
    if not os.path.exists(contacts_csv):
        raise FileNotFoundError(f"Missing contacts file: {contacts_csv}")
    df = pd.read_csv(contacts_csv)
    df["phone"] = df["phone"].astype(str)
    return df

def read_messages(messages_csv):
    """
    messages_to_send.csv columns (example):
      message_id,text,priority,media_path,caption,intended_class(optional)
    """
    if not os.path.exists(messages_csv):
        raise FileNotFoundError(f"Missing messages file: {messages_csv}")
    df = pd.read_csv(messages_csv)
    df["priority"] = df.get("priority", 1).fillna(1).astype(int)
    df["media_path"] = df.get("media_path")
    df["caption"] = df.get("caption")
    df["intended_class"] = df.get("intended_class")
    return df

def read_training_messages(training_csv):
    """
    training/message_training.csv columns:
      text,label    # label in {promotional, informational, personal}
    """
    return pd.read_csv(training_csv)

def read_contact_meta(meta_csv):
    """
    training/contact_meta.csv columns:
      phone,engagement,last_interaction_days,feature_x,feature_y,...
    """
    return pd.read_csv(meta_csv)
