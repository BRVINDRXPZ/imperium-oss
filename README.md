# Imperium OSS

A local-first opportunity intelligence toolkit for independent businesses and small contractors. MIT licensed.

## Current prototype (v0.1)

Import opportunities from CSV, validate input, rank active leads using transparent service-fit and pipeline-stage scores, and report potential pipeline value. No API keys, external dependencies or cloud account required.

## Quick start

Requires Python 3.10+.

```sh
python imperium.py examples/demo.csv
python -m unittest -v
```

The example data is synthetic. Bring your own CSV with columns: name, service, stage, value, fit (integer 0–5), source. Supported stages: new, qualified, quoted, won, lost. Closed opportunities are excluded from the active report. Fit contributes up to 50 points; stage adds 10–30 points. Ties favor higher estimated value. Scores are heuristics, not predicted conversion probabilities.

## Roadmap

- Public-data import adapters and deduplication
- Configurable scoring and local CRM storage
- Optional AI-assisted categorization
- Follow-up reminders and reporting
- More validation tests and contributor documentation

## Contributing

Open issues for reproducible bugs or suggested improvements. Pull requests with tests are welcome. Avoid committing private customer records, credentials or sensitive data.

This project is newly launched; adoption and external contributors have not yet been established.

## License

MIT.
