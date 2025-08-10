from django.shortcuts import render,redirect
from .scraper.faridabad_district_court_playwright import fetch_case_data
from .models import QueryLog

def index(request):
    context = {}

    if request.method == "POST":
        case_type = request.POST["case_type"]
        case_number = request.POST["case_number"]
        filing_year = request.POST["filing_year"]
        print("==> Submitted:", case_type, case_number, filing_year)

        try:
            result = fetch_case_data(case_type, case_number, filing_year)
            print("==> Fetched Result:", result)
            context["case_info"] = result

            # Save query log
            QueryLog.objects.create(
                case_type=case_type,
                case_number=case_number,
                filing_year=filing_year,
                raw_response=str(result)
            )
            # return redirect("/index/")
        
        except Exception as e:
            print("==> Exception:", e)
            context["error"] = "No data found for the submitted details. Please try a different case number or year."

            # return redirect("/index/")

    return render(request, "index.html", context)
