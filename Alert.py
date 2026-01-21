from winotify import Notification, audio


def Alert(text):
    icon_path = r"C:\Users\tusha\Documents\MY-Projects\full-functional-jarvis\msgLogo.png"

    toast = Notification(
        app_id = "J.A.R.V.I.S 🤖",
        title = text,
        duration="long",
        icon = icon_path
    )
    toast.set_audio(audio.Default, loop=False)
    toast.show()
