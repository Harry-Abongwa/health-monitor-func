import datetime
import logging
import os
import json
import requests
import azure.functions as func

app = func.FunctionApp()

# ---------- Config from environment variables ----------
# Comma-separated list of URLs to check
HEALTHCHECK_URLS = [
    u.strip()
    for u in os.getenv("HEALTHCHECK_URLS", "").split(",")
    if u.strip()
]

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
ALERT_TO = os.getenv("ALERT_TO")        # Your email
ALERT_FROM = os.getenv("ALERT_FROM", ALERT_TO)  # From email (verified in SendGrid)


def send_alert(subject: str, message: str) -> None:
    """Send an email via SendGrid if alert settings are configured."""
    if not (SENDGRID_API_KEY and ALERT_TO and ALERT_FROM):
        logging.warning(
            "Alert requested but SENDGRID_API_KEY/ALERT_TO/ALERT_FROM "
            "are not all configured. Skipping email."
        )
        return

    try:
        payload = {
            "personalizations": [{"to": [{"email": ALERT_TO}]}],
            "from": {"email": ALERT_FROM},
            "subject": subject,
            "content": [
                {
                    "type": "text/plain",
                    "value": message,
                }
            ],
        }

        headers = {
            "Authorization": f"Bearer {SENDGRID_API_KEY}",
            "Content-Type": "application/json",
        }

        resp = requests.post(
            "https://api.sendgrid.com/v3/mail/send",
            headers=headers,
            json=payload,
            timeout=10,
        )

        if resp.status_code >= 400:
            logging.error(
                "Failed to send alert email via SendGrid. "
                "status=%s body=%s",
                resp.status_code,
                resp.text,
            )
        else:
            logging.info("Alert email sent successfully via SendGrid.")

    except Exception as e:
        logging.exception("Unexpected error while sending alert email: %s", e)


@app.function_name(name="healthchecktimer")
@app.schedule(
    schedule="0 */5 * * * *",  # every 5 minutes
    arg_name="myTimer",
    run_on_startup=False,
    use_monitor=True,
)
def healthchecktimer(myTimer: func.TimerRequest) -> None:
    """Timer-triggered function that checks health endpoints and alerts on failure."""
    utc_now = datetime.datetime.utcnow().isoformat()

    if myTimer.past_due:
        logging.warning("The timer is past due!")

    if not HEALTHCHECK_URLS:
        logging.warning("No HEALTHCHECK_URLS configured. Nothing to check.")
        return

    results = []

    for url in HEALTHCHECK_URLS:
        try:
            start_time = datetime.datetime.utcnow()
            resp = requests.get(url, timeout=10)
            duration_ms = (datetime.datetime.utcnow() - start_time).total_seconds() * 1000

            ok = 200 <= resp.status_code < 300

            result = {
                "url": url,
                "status_code": resp.status_code,
                "ok": ok,
                "duration_ms": round(duration_ms, 1),
            }
            results.append(result)

            log_msg = (
                "Health check for %s -> status=%s ok=%s duration_ms=%s"
                % (url, resp.status_code, ok, result["duration_ms"])
            )

            if ok:
                logging.info(log_msg)
            else:
                logging.error(log_msg)

        except Exception as e:
            result = {
                "url": url,
                "status_code": None,
                "ok": False,
                "error": str(e),
            }
            results.append(result)
            logging.exception("Health check FAILED for %s", url)

    failed = [r for r in results if not r["ok"]]

    if failed:
        # Build a compact alert message
        subject = f"[ALERT] {len(failed)} health check(s) FAILED at {utc_now}"
        body = "Failed checks:\n\n" + json.dumps(failed, indent=2)
        send_alert(subject, body)

    logging.info(
        "Health check timer function executed at %s with results=%s",
        utc_now,
        json.dumps(results),
    )