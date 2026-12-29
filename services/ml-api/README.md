# ml-api

`projects/` içindeki modelleri HTTP ile sunar; kendi iş mantığı yoktur.

```bash
uv run uvicorn ml_api.main:app --port 8000 --reload
```

Etkileşimli API dokümanı: <http://127.0.0.1:8000/docs>
