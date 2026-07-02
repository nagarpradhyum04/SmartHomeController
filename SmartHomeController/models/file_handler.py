import json
import os

# ---------------- FILE PATHS ---------------- #

DATA_FILE = "data/devices.json"
REQUEST_FILE = "data/requests.json"
ACTIVITY_FILE = "data/activity.json"


# ---------------- DEVICE FUNCTIONS ---------------- #

def load_devices():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        try:
            return json.load(file)
        except:
            return []


def save_devices(devices):
    with open(DATA_FILE, "w") as file:
        json.dump(devices, file, indent=4)


def save_device(device):
    devices = load_devices()
    devices.append(device)
    save_devices(devices)


def delete_device(device_id):
    devices = load_devices()
    devices = [d for d in devices if d["id"] != device_id]
    save_devices(devices)


def get_device(device_id):
    devices = load_devices()

    for d in devices:
        if d["id"] == device_id:
            return d

    return None


def update_device(device_id, updated_device):
    devices = load_devices()

    for i, d in enumerate(devices):
        if d["id"] == device_id:
            devices[i] = updated_device
            break

    save_devices(devices)


# ---------------- HASH MAP ---------------- #

def create_hashmap():
    devices = load_devices()

    device_map = {}

    for device in devices:
        device_map[device["id"]] = device

    return device_map


# ---------------- QUEUE FUNCTIONS ---------------- #

def load_requests():
    if not os.path.exists(REQUEST_FILE):
        return []

    with open(REQUEST_FILE, "r") as file:
        try:
            return json.load(file)
        except:
            return []


def save_requests(requests):
    with open(REQUEST_FILE, "w") as file:
        json.dump(requests, file, indent=4)


def add_request(request):
    requests = load_requests()
    requests.append(request)
    save_requests(requests)


def remove_first_request():
    requests = load_requests()

    if requests:
        requests.pop(0)
        save_requests(requests)


# ---------------- ACTIVITY FUNCTIONS ---------------- #

def load_activity():
    if not os.path.exists(ACTIVITY_FILE):
        return []

    with open(ACTIVITY_FILE, "r") as file:
        try:
            return json.load(file)
        except:
            return []


def save_activity(activity):
    with open(ACTIVITY_FILE, "w") as file:
        json.dump(activity, file, indent=4)


def add_activity(log):
    activity = load_activity()
    activity.append(log)
    save_activity(activity)