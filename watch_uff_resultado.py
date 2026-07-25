#!/usr/bin/env python3
"""
Polling: monitors UFF IC selection results page and fires a native macOS alert
when "Mestrado (2026/2)" appears (i.e. changes from 2026/1).
Stdlib only. Stop with Ctrl-C.
"""

import subprocess
import sys
import time
import urllib.request
import urllib.error

URL = "https://www.ic.uff.br/resultados-de-selecoes/"
TARGET = "Mestrado (2026/2)"
OLD = "Mestrado (2026/1)"
INTERVAL = 60
TIMEOUT = 20


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read().decode("utf-8", errors="replace")


def alert(title, msg):
    script = 'display alert "%s" message "%s" as critical buttons {"OK"} default button "OK"' % (title, msg)
    subprocess.run(["osascript", "-e", script], check=False)
    subprocess.Popen(["afplay", "/System/Library/Sounds/Glass.aiff"])


def main():
    print("Watching: " + URL)
    print("Looking for: " + TARGET)
    print("Polling every %ds. Ctrl-C to stop.\n" % INTERVAL)

    n = 0
    confirmed = False

    while True:
        n += 1
        try:
            html = fetch(URL)
        except urllib.error.URLError as e:
            print("[%d] network error: %s" % (n, e.reason))
        except Exception as e:
            print("[%d] error: %s" % (n, e))
        else:
            has_new = TARGET in html
            has_old = OLD in html

            if has_new:
                msg = "Pagina agora mostra '" + TARGET + "'."
                print("[%d] MATCH - %s" % (n, msg))
                alert("UFF IC - Resultado", msg)
                return 0

            if has_old and not confirmed:
                confirmed = True
                print("[%d] confirmed: ainda mostra %s. Aguardando troca." % (n, OLD))

            if not has_old and not has_new:
                print("[%d] nem '%s' nem '%s' na pagina." % (n, OLD, TARGET))
            elif has_old:
                print("[%d] ainda %s..." % (n, OLD))

        time.sleep(INTERVAL)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nbye.")
        sys.exit(0)
