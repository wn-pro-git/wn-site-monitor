"""A dependency-free HTTP(S) availability check for explicitly supplied URLs."""
import argparse
import json
import ssl
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def check(url, timeout=10):
    parsed = urlsplit(url)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username is not None or parsed.password is not None:
        raise ValueError('Expected an HTTP(S) URL without embedded credentials')
    started = time.monotonic()
    status, error = None, None
    try:
        with urlopen(Request(url, headers={'User-Agent': 'WN-Site-Monitor/0.1'}), timeout=timeout, context=ssl.create_default_context()) as response:
            status = response.status
    except HTTPError as exc:
        status = exc.code
        exc.close()
    except (URLError, OSError) as exc:
        error = type(exc).__name__
    return {'status': status, 'ok': status is not None and 200 <= status < 300,
            'elapsed_ms': round((time.monotonic() - started) * 1000), 'error': error}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('url')
    parser.add_argument('--timeout', type=float, default=10)
    args = parser.parse_args()
    if not 0 < args.timeout <= 120:
        parser.error('timeout must be greater than zero and at most 120 seconds')
    try:
        result = check(args.url, args.timeout)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
