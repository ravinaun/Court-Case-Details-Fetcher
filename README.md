#  Court Case Data Fetcher (Django + Playwright)

A Django web application that fetches case details from the Faridabad District Court website using **Playwright** automation.  
Supports manual CAPTCHA solving during the scraping process and logs all search queries into a database.

---

## Features

- Django-based web form to submit case details:
  - **Case Type**
  - **Case Number**
  - **Filing Year**
- Uses **Playwright** to automate browser interactions with the court website.
- Manual CAPTCHA solving via visible browser window (`headless=False`).
- Extracts:
  - Parties involved
  - Filing date
  - Next hearing date
  - PDF of the latest court order (if available)
- Logs each query into the database for auditing.

---
I have used Faridabad district court and trying to fetch details using "https://services.ecourts.gov.in/ecourtindia_v6"

