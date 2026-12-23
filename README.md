# WN Site Monitor

An early-stage, dependency-free Python CLI for checking HTTP(S) availability and response latency. Intended for maintainers checking websites they own or are authorized to monitor.

## Quick start

Requires Python 3.9 or later.

```sh
python monitor.py https://example.com --timeout 10
python -m unittest discover -s tests
```

The CLI prints a JSON result with the final HTTP status, success flag, elapsed request time in milliseconds, and an error category, if any. Standard HTTPS certificate validation is enabled. Redirects are followed using Python's standard HTTP client. The exit code is zero for a 2xx response and one for a failed check. The tool does not store results or send telemetry.

## Roadmap

Potential future features: DNS and TLS diagnostics, robots.txt and sitemap validation, and configurable reporting. These are not implemented yet.

## Security and privacy

Use this CLI locally with trusted URLs. Do not expose it as a public URL-checking endpoint without implementing SSRF protection and other appropriate controls. Never commit credentials, real monitoring target lists, private logs, or customer data. No production configuration is included.

## License

MIT.
