This project is a Python-based tool designed to automatically extract and filter Google Maps reviews from a specific location using its place_id, and send real-time error notifications via Telegram Bot in case of failure.

⸻

 Core Features:
	•	Google Places API Integration
Retrieves full details (including reviews) using the official Google Maps API.
	•	Smart Review Filtering
Only includes meaningful reviews with more than 30 characters, ensuring higher-quality data.
	•	Multiformat Output
Saves filtered reviews in both .json and .csv formats for use in analytics or reporting.
	•	Telegram Alerting System
If any error occurs during the scraping or saving process, a detailed alert is sent via Telegram to notify the developer immediately.

⸻

 Extracted Data Includes:
	•	Reviewer name
	•	Rating (1–5 stars)
	•	Time of review (relative)
	•	Review text (cleaned and formatted)

⸻

 Use Cases:
	•	Reputation monitoring for businesses
	•	Sentiment analysis and review insights
	•	Client dashboards or internal quality control tools

⸻

 Tech Stack & Skills Demonstrated:
	•	Python
	•	googlemaps API client
	•	pandas for data formatting
	•	json and csv data handling
	•	Telegram Bot API integration (requests)
	•	Exception handling and logging

⸻
