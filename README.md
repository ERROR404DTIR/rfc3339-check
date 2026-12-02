# rfc3339-check

Validate and normalize RFC 3339 timestamps while preserving timezone offsets.

A zero-dependency Python CLI for checking timestamp fields in API fixtures, application logs and event exports. It works locally and never contacts a remote service.

## Requirements
- Python 3.11+
- No third-party packages

## Usage

```bash
python3 main.py --help
python3 main.py --self-test
python3 main.py 2026-12-03T00:00:00Z 2026-12-03T03:30:00+03:30
```

Accepted values are normalized to ISO form. Invalid values are reported to stderr while the remaining values continue to be checked.

## Checks
- Full date and time with seconds
- Optional fractional seconds
- UTC marker (`Z`) or explicit numeric offset
- Calendar validity, including month lengths and leap days

## Tests

```bash
python3 -m unittest discover -s tests -v
```

This is a focused RFC 3339 checker, not a natural-language date parser. Inputs such as `tomorrow`, dates without a time, and timestamps without a timezone are rejected.

## License
MIT.
