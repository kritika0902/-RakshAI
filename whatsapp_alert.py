import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()  # reads the .env file

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_whatsapp = os.getenv("TWILIO_WHATSAPP_NUMBER")
my_whatsapp = os.getenv("MY_WHATSAPP_NUMBER")

client = Client(account_sid, auth_token)

def send_alert_whatsapp(location, safety_score, reasons):
    reasons_text = ", ".join(reasons) if reasons else "Multiple risk factors"
    
    message_body = (
        f"🚨 RakshAI ALERT 🚨\n"
        f"Unusual journey activity detected.\n"
        f"Safety Score: {safety_score}/100\n"
        f"Reasons: {reasons_text}\n"
        f"Last location: {location}\n"
        f"Google Maps: https://maps.google.com/?q={location[0]},{location[1]}"
    )
    
    message = client.messages.create(
        body=message_body,
        from_=twilio_whatsapp,
        to=my_whatsapp
    )
    
    print(f"✅ WhatsApp alert sent! Message SID: {message.sid}")
    return message.sid


# Test it
if __name__ == "__main__":
    test_location = (26.4700, 80.3600)
    test_score = 95
    test_reasons = ["Route deviation of 1.2 km", "Stopped for 8 min at low speed", "Night time travel"]
    
    send_alert_whatsapp(test_location, test_score, test_reasons)