from plyer import notification


def show_notification():

    notification.notify(
        title="Automation Completed",
        message="Files sorted and ZIP backup created successfully!",
        timeout=5
    )