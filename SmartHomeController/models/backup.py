import shutil
import os

def backup_data():
    os.makedirs("backup", exist_ok=True)

    shutil.copy("data/devices.json", "backup/devices_backup.json")
    shutil.copy("data/requests.json", "backup/requests_backup.json")
    shutil.copy("data/activity.json", "backup/activity_backup.json")


def restore_data():
    shutil.copy("backup/devices_backup.json", "data/devices.json")
    shutil.copy("backup/requests_backup.json", "data/requests.json")
    shutil.copy("backup/activity_backup.json", "data/activity.json")