#!/usr/bin/env python3
import argparse
import json
import urllib.request
import urllib.parse
import urllib.error
import re
import sys

NVD_API = "https://services.nvd.nist.gov/rest/json/cves/2.0"

CISA_KEV = (
    "https://www.cisa.gov/sites/default/files/feeds/"
    "known_exploited_vulnerabilities.json"
)

GITHUB_API = "https://api.github.com/search/repositories"


def request_json(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Vuln-Search/1.0",
            "Accept": "application/json"
        }
    )

    with urllib.request.urlopen(req, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))