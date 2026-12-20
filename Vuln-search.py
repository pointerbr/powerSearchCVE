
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


def get_description(cve):
    for item in cve.get("descriptions", []):
        if item.get("lang") == "en":
            return item.get("value")

    return "Descrição indisponível."


def get_cvss(cve):
    metrics = cve.get("metrics", {})

    for key in (
        "cvssMetricV40",
        "cvssMetricV31",
        "cvssMetricV30",
        "cvssMetricV2"
    ):
        entries = metrics.get(key, [])

        if entries:
            data = entries[0].get("cvssData", {})

            return (
                data.get("baseScore"),
                data.get("baseSeverity"),
                data.get("vectorString")
            )

    return "N/A", "N/A", "N/A"


def print_cve(item, verbose=False):
    cve = item.get("cve", item)

    identifier = cve.get("id", "Unknown")
    description = get_description(cve)

    score, severity, vector = get_cvss(cve)

    print("\n" + "=" * 65)
    print("[CVE]", identifier)
    print("[CVSS]", score)
    print("[SEVERIDADE]", severity)

    print("\n[DESCRIÇÃO]")
    print(description)

    if verbose:
        print("\n[INFORMAÇÕES ADICIONAIS]")

        print("[PUBLICAÇÃO]", cve.get("published"))
        print("[MODIFICAÇÃO]", cve.get("lastModified"))
        print("[VETOR CVSS]", vector)

        print("\n[WEAKNESSES / CWE]")

        for weakness in cve.get("weaknesses", []):
            for entry in weakness.get("description", []):
                print("-", entry.get("value"))

        print("\n[REFERÊNCIAS]")

        for reference in cve.get("references", []):
            print("-", reference.get("url"))

    print(
        "\n[NVD] https://nvd.nist.gov/vuln/detail/"
        + identifier
    )


def cve_search(identifier, verbose=False):
    if not re.fullmatch(r"CVE-\d{4}-\d{4,}", identifier, re.I):
        print("[!] Identificador CVE inválido.")
        return

    params = urllib.parse.urlencode({
        "cveId": identifier.upper()
    })

    try:
        data = request_json(NVD_API + "?" + params)

        results = data.get("vulnerabilities", [])

        if not results:
            print("[!] CVE não encontrada.")
            return

        print_cve(results[0], verbose)

    except Exception as error:
        print("[ERRO]", error)


def search_github(query, limit):
    params = urllib.parse.urlencode({
        "q": query + " exploit OR poc",
        "sort": "updated",
        "per_page": min(limit, 30)
    })

    try:
        data = request_json(GITHUB_API + "?" + params)

        print("\n[GITHUB - REPOSITÓRIOS RELACIONADOS]")

        for repo in data.get("items", []):
            print("\nNome:", repo.get("full_name"))
            print("Descrição:", repo.get("description"))
            print("URL:", repo.get("html_url"))

    except Exception as error:
        print("[!] GitHub indisponível:", error)


def search_cves(query, limit, verbose=False):
    params = urllib.parse.urlencode({
        "keywordSearch": query,
        "resultsPerPage": min(limit, 200)
    })

    try:
        data = request_json(NVD_API + "?" + params)

        results = data.get("vulnerabilities", [])

        print(f"\n[+] Resultados encontrados: {len(results)}")

        for item in results:
            print_cve(item, verbose)

        search_github(query, min(limit, 10))

    except Exception as error:
        print("[ERRO]", error)


def zero_day_search(query, limit):
    try:
        data = request_json(CISA_KEV)

        vulnerabilities = data.get("vulnerabilities", [])

        query = query.lower()

        results = []

        for item in vulnerabilities:
            searchable = " ".join([
                str(item.get("cveID", "")),
                str(item.get("vendorProject", "")),
                str(item.get("product", "")),
                str(item.get("vulnerabilityName", "")),
                str(item.get("shortDescription", ""))
            ]).lower()

            if query in searchable:
                results.append(item)

        print("\n[ZERO-DAY / INTELIGÊNCIA DE VULNERABILIDADES]")
        print("[!] KEV registra exploração conhecida; não confirma zero-day.")

        for item in results[:limit]:
            print("\n" + "=" * 60)

            print("CVE:", item.get("cveID"))
            print("Nome:", item.get("vulnerabilityName"))
            print("Fornecedor:", item.get("vendorProject"))
            print("Produto:", item.get("product"))

            print("Data de inclusão:", item.get("dateAdded"))
            print("Prazo de correção:", item.get("dueDate"))

            print("Descrição:", item.get("shortDescription"))

            print(
                "Ransomware conhecido:",
                item.get("knownRansomwareCampaignUse")
            )

        print("\nTotal:", len(results))

    except Exception as error:
        print("[ERRO]", error)


def main():
    parser = argparse.ArgumentParser(
        prog="VulnSearch",
        description="CVE, Exploit e Zero-Day Intelligence"
    )

    sub = parser.add_subparsers(
        dest="command",
        required=True
    )

    cve = sub.add_parser("CVE")
    cve.add_argument("identifier")
    cve.add_argument("-V", "--verbose", action="store_true")

    search = sub.add_parser("Search")
    search.add_argument("query")
    search.add_argument("-L", "--limit", type=int, default=20)
    search.add_argument("-V", "--verbose", action="store_true")

    zero = sub.add_parser("Zero-day")
    zero.add_argument("query")
    zero.add_argument("-L", "--limit", type=int, default=20)

    args = parser.parse_args()

    if hasattr(args, "limit") and not 1 <= args.limit <= 200:
        parser.error("-L deve estar entre 1 e 200.")

    if args.command == "CVE":
        cve_search(args.identifier, args.verbose)

    elif args.command == "Search":
        search_cves(args.query, args.limit, args.verbose)

    elif args.command == "Zero-day":
        zero_day_search(args.query, args.limit)


if __name__ == "__main__":
    main()
