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