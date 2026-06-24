"""
HTML report generator for RESTful Booker API automation.
"""

from datetime import datetime


class HTMLReportGenerator:
    def __init__(self, test_results):
        self.test_results = test_results
        self.generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def _row_color(self, status):
        if status == "Pass":
            return "#e6ffed"
        if status == "Fail":
            return "#ffe6e6"
        return "#f0f0f0"

    def generate_html(self):
        total = len(self.test_results)
        passed = sum(1 for r in self.test_results if r["status"] == "Pass")
        failed = sum(1 for r in self.test_results if r["status"] == "Fail")
        pass_rate = round((passed / total * 100), 2) if total > 0 else 0

        rows = ""
        for result in self.test_results:
            rows += f"""
            <tr style='background:{self._row_color(result['status'])}'>
                <td>{result['test_name']}</td>
                <td>{result['status']}</td>
                <td>{result['duration']}s</td>
                <td>{result['actual_result']}</td>
                <td>{result['error_message']}</td>
            </tr>
            """

        html = f"""<!DOCTYPE html>
<html lang='en'>
<head>
    <meta charset='UTF-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
    <title>RESTful Booker API Automation Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; background: #f2f2f2; padding: 20px; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; }}
        .summary {{ display: flex; gap: 20px; margin-bottom: 20px; }}
        .card {{ flex: 1; background: #fafafa; padding: 15px; border-radius: 8px; border: 1px solid #e0e0e0; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th, td {{ padding: 12px; border: 1px solid #ddd; text-align: left; }}
        th {{ background: #4a76c7; color: white; }}
    </style>
</head>
<body>
    <div class='container'>
        <h1>RESTful Booker API Automation Report</h1>
        <p>Generated at: {self.generated_at}</p>
        <div class='summary'>
            <div class='card'><strong>Total tests</strong><p>{total}</p></div>
            <div class='card'><strong>Passed</strong><p>{passed}</p></div>
            <div class='card'><strong>Failed</strong><p>{failed}</p></div>
            <div class='card'><strong>Pass rate</strong><p>{pass_rate}%</p></div>
        </div>
        <table>
            <thead>
                <tr>
                    <th>Test Name</th>
                    <th>Status</th>
                    <th>Duration</th>
                    <th>Actual Result</th>
                    <th>Error Message</th>
                </tr>
            </thead>
            <tbody>
                {rows}
            </tbody>
        </table>
    </div>
</body>
</html>"""
        return html
