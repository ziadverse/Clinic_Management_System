# The entry point — same job as main.py in the other two apps:

#Creates the PySide QApplication
#Opens auth_window.py first (login)
#Once logged in successfully, opens xray_window.py
#Starts the socket client connection (so this app can receive "x-ray requested" events from the doctor, and send "x-ray ready" events back)