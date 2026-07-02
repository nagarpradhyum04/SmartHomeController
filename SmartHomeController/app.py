from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
from models.file_handler import (
    save_device,
    load_devices,
    delete_device,
    get_device,
    update_device,
    create_hashmap,
    load_requests,
    add_request,
    remove_first_request,
    save_devices,
    load_activity,
    add_activity
)
from models.backup import backup_data, restore_data

app = Flask(__name__)


# ---------------- DASHBOARD ---------------- #

@app.route("/")
def dashboard():
    devices = load_devices()

    active = sum(1 for d in devices if d["status"] == "ON")
    inactive = sum(1 for d in devices if d["status"] == "OFF")
    faulty = sum(1 for d in devices if d["status"] == "FAULTY")

    return render_template(
        "index.html",
        total=len(devices),
        active=active,
        inactive=inactive,
        faulty=faulty
    )


# ---------------- ADD DEVICE ---------------- #

@app.route("/add-device", methods=["GET", "POST"])
def add_device():

    if request.method == "POST":

        device = {
            "id": request.form["id"],
            "name": request.form["name"],
            "type": request.form["type"],
            "status": request.form["status"],
            "location": request.form["location"]
        }

        save_device(device)

        return redirect(url_for("dashboard"))

    return render_template("add_device.html")


# ---------------- DEVICE LIST ---------------- #

@app.route("/devices")
def devices():

    device_list = load_devices()

    return render_template(
        "devices.html",
        devices=device_list
    )


# ---------------- EDIT ---------------- #

@app.route("/edit/<device_id>", methods=["GET", "POST"])
def edit(device_id):

    device = get_device(device_id)

    if device is None:
        return "Device Not Found"

    if request.method == "POST":

        updated = {
            "id": request.form["id"],
            "name": request.form["name"],
            "type": request.form["type"],
            "status": request.form["status"],
            "location": request.form["location"]
        }

        update_device(device_id, updated)

        return redirect(url_for("devices"))

    return render_template(
        "edit_device.html",
        device=device
    )


# ---------------- DELETE ---------------- #

@app.route("/delete/<device_id>")
def delete(device_id):

    delete_device(device_id)

    return redirect(url_for("devices"))


# ---------------- SEARCH ---------------- #

@app.route("/search")
def search():

    device = None

    device_id = request.args.get("id")

    if device_id:

        hashmap = create_hashmap()

        device = hashmap.get(device_id)

    return render_template(
        "search.html",
        device=device,
        request=request
    )


# ---------------- CONTROL PANEL ---------------- #

@app.route("/control")
def control():

    devices = load_devices()
    requests = load_requests()

    return render_template(
        "control.html",
        devices=devices,
        requests=requests
    )


# ---------------- ADD TO QUEUE ---------------- #

@app.route("/queue/<device_id>")
def queue_request(device_id):

    devices = load_devices()

    for device in devices:

        if device["id"] == device_id:

            new_status = "OFF" if device["status"] == "ON" else "ON"

            add_request({
                "id": device["id"],
                "name": device["name"],
                "status": new_status
            })

            break

    return redirect(url_for("control"))


# ---------------- PROCESS NEXT ---------------- #

@app.route("/process-next")
def process_next():

    requests = load_requests()

    if requests:

        req = requests[0]

        devices = load_devices()

        for device in devices:
            if device["id"] == req["id"]:
                device["status"] = req["status"]
                break

        save_devices(devices)

        add_activity({
            "time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
            "device": req["name"],
            "status": req["status"]
        })

        remove_first_request()

    return redirect(url_for("control"))


# ---------------- PLACEHOLDER PAGES ---------------- #

@app.route("/activity")
def activity():

    logs = load_activity()

    return render_template(
        "activity.html",
        logs=logs
    )
@app.route("/reports")
def reports():

    devices = load_devices()
    requests = load_requests()
    activity = load_activity()

    total = len(devices)
    active = sum(1 for d in devices if d["status"] == "ON")
    inactive = sum(1 for d in devices if d["status"] == "OFF")
    faulty = sum(1 for d in devices if d["status"] == "FAULTY")

    return render_template(
        "reports.html",
        total=total,
        active=active,
        inactive=inactive,
        faulty=faulty,
        pending=len(requests),
        activities=len(activity)
    )


@app.route("/backup")
def backup():
    backup_data()
    return redirect(url_for("dashboard"))


@app.route("/restore")
def restore():
    restore_data()
    return redirect(url_for("dashboard"))

# ---------------- NIGHT MODE ---------------- #

@app.route("/automation/night")
def night_mode():

    devices = load_devices()

    for device in devices:

        # Turn OFF all lights
        if device["type"].lower() == "light":
            device["status"] = "OFF"

        # Turn OFF all fans
        elif device["type"].lower() == "fan":
            device["status"] = "ON"

        # Turn ON all ACs
        elif device["type"].lower() == "ac":
            device["status"] = "ON"

        # Turn OFF all TVs
        elif device["type"].lower() == "tv":
            device["status"] = "OFF"

    save_devices(devices)

    add_activity({
        "time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
        "device": "Automation",
        "status": "Night Mode Activated"
    })

    return redirect(url_for("devices"))

# ---------------- MORNING MODE ---------------- #

# ---------------- MORNING MODE ---------------- #

@app.route("/automation/morning")
def morning_mode():

    devices = load_devices()

    for device in devices:

        # Turn ON all lights
        if device["type"].lower() == "light":
            device["status"] = "ON"

        # Turn ON all fans
        elif device["type"].lower() == "fan":
            device["status"] = "ON"

        # Turn OFF all ACs
        elif device["type"].lower() == "ac":
            device["status"] = "OFF"

        # Turn OFF all TVs
        elif device["type"].lower() == "tv":
            device["status"] = "OFF"

    save_devices(devices)

    add_activity({
        "time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
        "device": "Automation",
        "status": "Morning Mode Activated"
    })

    return redirect(url_for("control"))
if __name__ == "__main__":
    app.run(debug=True)