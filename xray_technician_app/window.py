# The technician's main (and likely only) working screen. Based on the workflow you described, it needs:

# A list of patients waiting for an x-ray — populated whenever the doctor sends an x-ray request event. Calls xray_service to fetch/display these (patients with xray status waiting).
# A way to upload the x-ray image for a selected patient — a file picker button, saving the image path via xray_service → xray_repository.
# A "mark ready" action — once the image is uploaded, this updates that x-ray's status to ready in the database and sends an event over the socket (EVENT_XRAY_READY, with the patient id) so the secretary's app knows to move that patient into position in the queue.