from collections import Counter


class ReportGenerator:
    def __init__(self, incidents):
        self.incidents = incidents

    def generate_html(self):

        type_count = Counter(i.type for i in self.incidents)
        severity_count = Counter(i.severity for i in self.incidents)
        team_count = Counter(i.assigned_team for i in self.incidents)

        html = f"""
        <html>
        <head>
            <title>Incident Report</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background: #f4f6f9;
                    margin: 0;
                    padding: 0;
                }}

                .header {{
                    background: #1f3c6d;
                    color: white;
                    padding: 20px 40px;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.2);
                }}

                .header h1 {{
                    margin: 0;
                    font-size: 28px;
                }}

                .header p {{
                    margin-top: 8px;
                    font-size: 14px;
                    color: #dcdcdc;
                }}

                .container {{
                    width: 90%;
                    margin: 30px auto;
                }}

                .section {{
                    background: white;
                    padding: 25px;
                    border-radius: 12px;
                    margin-bottom: 25px;
                    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
                }}

                .section h2 {{
                    color: #1f3c6d;
                    margin-bottom: 20px;
                    border-bottom: 2px solid #eee;
                    padding-bottom: 10px;
                }}

                .cards {{
                    display: flex;
                    gap: 20px;
                    flex-wrap: wrap;
                }}

                .card {{
                    background: #fafafa;
                    border: 1px solid #ddd;
                    border-radius: 10px;
                    padding: 20px;
                    width: 150px;
                    text-align: center;
                    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
                }}

                .card h3 {{
                    margin: 0;
                    font-size: 32px;
                    color: #d35400;
                }}

                .card p {{
                    margin-top: 8px;
                    color: #666;
                }}

                .badge-container {{
                    margin: 15px 0;
                }}

                .badge {{
                    display: inline-block;
                    padding: 8px 15px;
                    margin: 5px;
                    border-radius: 20px;
                    font-size: 14px;
                    font-weight: bold;
                }}

                .type {{
                    background: #e3f2fd;
                    color: #1565c0;
                }}

                .severity {{
                    background: #fff3cd;
                    color: #d68910;
                }}

                .team {{
                    background: #fce4ec;
                    color: #ad1457;
                }}

                table {{
                    width: 100%;
                    border-collapse: collapse;
                    background: white;
                    border-radius: 10px;
                    overflow: hidden;
                }}

                th {{
                    background: #1f3c6d;
                    color: white;
                    padding: 12px;
                }}

                td {{
                    padding: 12px;
                    border-bottom: 1px solid #eee;
                }}

                tr:hover {{
                    background: #f9f9f9;
                }}

                /* Severity color badges */
                .severity-badge {{
                    padding: 6px 14px;
                    border-radius: 20px;
                    font-size: 12px;
                    font-weight: bold;
                    display: inline-block;
                    text-transform: uppercase;
                }}

                .critical {{
                    background: #fde2e2;
                    color: #c0392b;
                }}

                .high {{
                    background: #ffe5cc;
                    color: #d35400;
                }}

                .medium {{
                    background: #fff3cd;
                    color: #b8860b;
                }}

                .low {{
                    background: #d4edda;
                    color: #1e8449;
                }}
            </style>
        </head>

        <body>

        <div class="header">
            <h1> IT Incident Auto-Triage Report</h1>
            <p>Total Incidents: {len(self.incidents)}</p>
        </div>

        <div class="container">

            <div class="section">
                <h2>Summary</h2>
                <div class="cards">

                    <div class="card">
                        <h3>{len(self.incidents)}</h3>
                        <p>Total Incidents</p>
                    </div>

                    <div class="card">
                        <h3>{severity_count.get("critical", 0)}</h3>
                        <p>Critical</p>
                    </div>

                    <div class="card">
                        <h3>{severity_count.get("high", 0)}</h3>
                        <p>High</p>
                    </div>

                    <div class="card">
                        <h3>{type_count.get("security", 0)}</h3>
                        <p>Security Threats</p>
                    </div>

                </div>
            </div>

            <div class="section">
                <h2>Breakdown by Type</h2>
                <div class="badge-container">
        """

        for k, v in type_count.items():
            html += f"<span class='badge type'>{k}: {v}</span>"

        html += """
                </div>

                <h2>Breakdown by Severity</h2>
                <div class="badge-container">
        """

        for k, v in severity_count.items():
            html += f"<span class='badge severity'>{k}: {v}</span>"

        html += """
                </div>

                <h2>Breakdown by Team</h2>
                <div class="badge-container">
        """

        for k, v in team_count.items():
            html += f"<span class='badge team'>{k}: {v}</span>"

        html += """
                </div>
            </div>

            <div class="section">
                <h2>Incident Details</h2>
                <table>
                    <tr>
                        <th>ID</th>
                        <th>Title</th>
                        <th>Type</th>
                        <th>Severity</th>
                        <th>Team</th>
                        <th>SNOW</th>
                        <th>Jira</th>
                        <th>Azure</th>
                    </tr>
        """

        for i in self.incidents:
            severity_class = i.severity.lower()

            html += f"""
                    <tr>
                        <td>{i.id}</td>
                        <td>{i.title}</td>
                        <td>{i.type}</td>
                        <td>
                            <span class="severity-badge {severity_class}">
                                {i.severity}
                            </span>
                        </td>
                        <td>{i.assigned_team}</td>
                        <td>{i.ticket_ids.get('snow')}</td>
                        <td>{i.ticket_ids.get('jira')}</td>
                        <td>{i.ticket_ids.get('azure')}</td>
                    </tr>
            """

        html += """
                </table>
            </div>

        </div>
        </body>
        </html>
        """

        with open("output/report.html", "w", encoding="utf-8") as f:
            f.write(html)