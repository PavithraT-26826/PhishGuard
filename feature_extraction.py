
import re
import ipaddress
from urllib.parse import urlparse


SHORTENERS = [
    "bit.ly", "tinyurl.com", "t.co",
    "goo.gl", "ow.ly", "is.gd",
    "buff.ly", "cutt.ly"
]


def extract_features(url):

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    # 1. IP address
    try:
        ipaddress.ip_address(hostname)
        using_ip = -1
    except ValueError:
        using_ip = 1

    # 2. URL length
    if len(url) < 54:
        long_url = 1
    elif len(url) <= 75:
        long_url = 0
    else:
        long_url = -1

    # 3. URL shortener
    short_url = -1 if any(
        domain in hostname.lower()
        for domain in SHORTENERS
    ) else 1

    # 4. @ symbol
    symbol = -1 if "@" in url else 1

    # 5. Prefix / suffix
    prefix_suffix = -1 if "-" in hostname else 1

    # 6. Subdomains
    dot_count = hostname.count(".")

    if dot_count == 1:
        subdomains = 1
    elif dot_count == 2:
        subdomains = 0
    else:
        subdomains = -1

    # 7. HTTPS
    https = 1 if parsed.scheme.lower() == "https" else -1

    return {
        "UsingIP": using_ip,
        "LongURL": long_url,
        "ShortURL": short_url,
        "Symbol@": symbol,
        "PrefixSuffix-": prefix_suffix,
        "SubDomains": subdomains,
        "HTTPS": https
    }


if __name__ == "__main__":

    test_url = "https://example.com"

    print("Testing URL:", test_url)
    print("Extracted features:")
    print(extract_features(test_url))
