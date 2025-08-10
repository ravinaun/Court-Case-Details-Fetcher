from playwright.sync_api import sync_playwright

def fetch_case_data(case_type, case_number, filing_year):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # set to True later
        page = browser.new_page()

        try:
            # Step 1: Go directly to Faridabad district search page
            page.goto("https://services.ecourts.gov.in/ecourtindia_v6/?p=casestatus/index&state=HR&dist=FBD", timeout=60000)
            page.wait_for_load_state("networkidle")

            # Step 2: Wait for and close the validation modal if it appears
            try:
                page.wait_for_selector("#validateError", timeout=3000)
                page.keyboard.press("Escape")  # closes modal
            except:
                pass  # no modal

            # Step 3: Click 'Case Number' tab
            page.wait_for_selector("#casenumber-tabMenu", timeout=10000)
            page.click("#casenumber-tabMenu")

            # Step 4: Wait for form fields and fill them
            page.wait_for_selector("#casetype", timeout=10000)
            page.select_option("#casetype", case_type)
            page.fill("#caseno", case_number)
            page.fill("#caseyear", filing_year)

            # Step 5: Submit the form
            page.click("#submit1")
            page.wait_for_selector(".case_details", timeout=15000)

            # Step 6: Extract results
            parties = page.inner_text(".parties").strip()
            filing_date = page.inner_text(".fdate").strip()
            next_hearing = page.inner_text(".nxtdate").strip()

            # Step 7: Optional order PDF
            try:
                pdf_link = page.get_attribute("a[href*='order']", "href")
                if pdf_link and not pdf_link.startswith("http"):
                    pdf_link = "https://services.ecourts.gov.in" + pdf_link
            except:
                pdf_link = "Not available"

            browser.close()
            return {
                "parties": parties,
                "filing_date": filing_date,
                "next_hearing": next_hearing,
                "latest_order_pdf": pdf_link or "Not available"
            }

        except Exception as e:
            browser.close()
            raise Exception(f"Failed to fetch data using Playwright: {e}")





