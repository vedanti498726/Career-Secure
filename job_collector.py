import requests
import re
from html import unescape

def collect_jobs(limit=5):

    url = "https://remotive.com/api/remote-jobs"

    params = {
        "limit": limit
    }

    response = requests.get(url, params=params, timeout=15)

    response.raise_for_status()

    data = response.json()

    return data.get("jobs", [])


if __name__ == "__main__":

    jobs = collect_jobs(5)

    print("Jobs collected:", len(jobs))

    for job in jobs:
        print("\nJob Title:", job.get("title"))
        print("Company:", job.get("company_name"))
        print("URL:", job.get("url"))

def get_job_text(job):
    title = job.get("title", "")
    description = job.get("description", "")

    # Convert HTML line breaks into new lines
    description = re.sub(
        r"</p>|</div>|<br\s*/?>|</li>",
        "\n",
        description,
        flags=re.IGNORECASE
    )

    # Convert HTML characters
    description = unescape(description)

    # Remove remaining HTML tags
    description = re.sub(r"<[^>]+>", "", description)

    # Split into separate lines
    lines = [line.strip() for line in description.splitlines()]
    lines = [line for line in lines if line]

    # Keep only useful/short lines
    bullet_points = []

    for line in lines:
        # Remove existing bullet symbols
        line = re.sub(r"^[•●▪\-*]\s*", "", line)

        # Ignore very short headings
        if len(line) < 20:
            continue

        # Shorten very long lines
        if len(line) > 180:
            line = line[:177] + "..."

        bullet_points.append("• " + line)

        # Maximum 10 bullet points
        if len(bullet_points) >= 10:
            break

    description = "\n".join(bullet_points)

    return title, description
