# Publishing pydantic-ai-webz to PyPI

## Prerequisites

- PyPI account and API token with upload scope
- `twine` installed (`pip install twine build`)

## Build

```bash
cd packages/pydantic-ai
python -m pip install build
python -m build
```

Artifacts land in `dist/`:

- `pydantic_ai_webz-0.1.0-py3-none-any.whl`
- `pydantic_ai_webz-0.1.0.tar.gz`

## Upload

```bash
export TWINE_USERNAME=__token__
export TWINE_PASSWORD=pypi-xxxxxxxx
python -m twine upload dist/pydantic_ai_webz-*
```

Or use `uv publish` if configured.

## Verify

```bash
pip install pydantic-ai-webz
python -c "from pydantic_ai_webz import WebzNewsSearch; print(WebzNewsSearch)"
```
