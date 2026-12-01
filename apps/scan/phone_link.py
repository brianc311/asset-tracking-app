from scripts.make_dev_https_cert import lan_ipv4_addresses


def phone_scan_url(request, path: str) -> str:
    addresses = lan_ipv4_addresses()
    if not addresses:
        return ""
    if not path.startswith("/"):
        path = f"/{path}"
    scheme = "https" if request.is_secure() else "http"
    port = str(request.get_port())
    host = addresses[0]
    if (scheme == "https" and port == "443") or (scheme == "http" and port == "80"):
        return f"{scheme}://{host}{path}"
    return f"{scheme}://{host}:{port}{path}"
