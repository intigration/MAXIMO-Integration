# Maximo Integration Python Runtime

This repository contains a lightweight Python application that executes the
configuration defined in the existing Maximo integration project.  It reads
the `MAXIMOPRJ.xml` file included in the workspace, applies any XSL
transformations, and forwards messages to the appropriate Maximo web
endpoints.

## Features

* Parse `MAXIMOPRJ.xml` and expose source/destination points
* Apply XSLT transformations using `lxml`
* Send HTTP/SOAP requests with `requests`
* Simple CLI to invoke a point with an XML payload

## Getting Started

1. Create a virtualenv and install requirements:

   ```bash
   python -m venv venv
   source venv/Scripts/activate   # Windows
   pip install -r requirements.txt
   ```

2. Point the CLI at the project file and a payload:

   ```bash
   python app.py -c "..\Maximo Integration Configuration 1.042\MAXIMOPRJ.xml" \
       -d source -p WOPOST -f payload.xml
   ```

3. The response from the Maximo endpoint will be printed to stdout.

## Extending

* Add additional command‑line flags or hook in a web server to receive
  incoming requests.
* Implement caching, retry logic, or queueing if you run the runtime
  continuously.
* The XML/XSLT files already present in the workspace are used verbatim; no
  conversion is performed.

## Examples

An `examples` directory contains a minimal XML payload that can be used to
exercise the runtime against one of the source points in
`MAXIMOPRJ.xml`.

## Testing

There are basic unit tests under `tests/` that exercise the configuration
parser and transformer.  Run them with `pytest`.

## Packaging

A `pyproject.toml` file is provided; install the package in editable mode to
get a `maximo-run` command on your PATH:

```bash
pip install -e .
```
