"""
Entry point for executing RESTful Booker API automation.
"""

from test_runner import TestRunner
from report_generator import HTMLReportGenerator


def main():
    runner = TestRunner("automation/test_data.json")
    runner.execute_all_tests()
    report = HTMLReportGenerator([result.to_dict() for result in runner.results])
    html_content = report.generate_html()
    with open("reports/report.html", "w", encoding="utf-8") as report_file:
        report_file.write(html_content)
    print("Execution completed. Report written to reports/report.html")


if __name__ == "__main__":
    main()
