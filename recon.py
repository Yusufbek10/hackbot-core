# python, recon.py, Python 3.11, Linux
# Минимальный пассивный энумератор: DNS, HTTP-заголовки, сохранение в JSON
import json, socket, sys, urllib.request

def resolve(host):
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        return None

def headers(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "hackbot-core/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return dict(r.headers)
    except Exception as e:
        return {"error": str(e)}

def main(host):
    url = host if host.startswith("http") else f"https://{host}"
    out = {"host": host, "ip": resolve(host.split("//")[-1].split("/")[0]), "headers": headers(url)}
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "example.com")
