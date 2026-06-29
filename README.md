\# 🛡️ RakshAI — AI-Powered Journey Safety Monitor



RakshAI is an AI-powered safety system designed for women travelling alone in cabs and autos across India. It silently monitors a journey in real time, detects anomalies like route deviations and suspicious stops, and automatically alerts a trusted contact — with zero action required from the user.



\## 🚨 The Problem



Most safety apps require the user to press a panic button or speak a keyword when in danger. But in real threatening situations, victims often cannot act. RakshAI solves this by working \*\*passively\*\* — using only GPS data, with no button, no keyword, and no extra hardware.



\## ⚙️ How It Works



1\. Tracks the journey's GPS coordinates in real time

2\. Calculates \*\*route deviation\*\* from the expected path

3\. Detects \*\*suspicious stops\*\* (low speed for extended duration)

4\. Factors in \*\*time of day\*\* (night travel = higher risk)

5\. Combines all signals into a single weighted \*\*Safety Score (0–100)\*\*

6\. If the score crosses a threshold, automatically sends a \*\*WhatsApp alert\*\* with live location to a trusted contact



\## 🧠 The Scoring Engine (Core Innovation)



| Risk Factor | Score Added |

|---|---|

| Route deviation > 500m | +30 |

| Suspicious stop (low speed, 5+ min) | +25 |

| Night time travel (9 PM – 5 AM) | +15 |

| Night + isolated stop combo | +25 |



Alert triggers only when total score crosses \*\*60/100\*\* — this prevents false alarms from harmless situations like traffic signals or normal night travel.



\## 🛠️ Tech Stack



\- \*\*Backend:\*\* Python, Flask

\- \*\*Geolocation:\*\* Geopy (Haversine distance calculations)

\- \*\*Alerts:\*\* Twilio WhatsApp API

\- \*\*Frontend:\*\* HTML, CSS (Jinja2 templating)



\## 📸 Demo



!\[RakshAI Demo](demo-screenshot.png)



\## 🚀 Running Locally



\\`\\`\\`bash

pip install -r requirements.txt

python app.py

\\`\\`\\`



Then open `http://127.0.0.1:5000` in your browser.



\## 🔐 Environment Variables



Create a `.env` file with:

\\`\\`\\`

TWILIO\_ACCOUNT\_SID=your\_sid

TWILIO\_AUTH\_TOKEN=your\_token

TWILIO\_WHATSAPP\_NUMBER=whatsapp:+14155238886

MY\_WHATSAPP\_NUMBER=whatsapp:+91xxxxxxxxxx

\\`\\`\\`



\## 🇮🇳 Why This Matters for India



Unlike CCTV-dependent safety solutions, RakshAI works on any Android phone with GPS — no infrastructure needed. It's built specifically for the realities of Indian cities and towns, where consistent surveillance infrastructure doesn't exist but smartphones do.



\## 👩‍💻 Built By



Kritika Srivastava — B.Tech CSE (Data Science), PSIT Kanpur

