"""HTTP-клиент для MPStats API с retry/backoff и логированием расхода квоты."""
import json
import time
import sys
from pathlib import Path
from typing import Optional, Union, List, Dict, Any
import httpx

from importlib import import_module
sys.path.insert(0, str(Path(__file__).resolve().parent))
config = import_module("00_config")

QUOTA_FILE = config.DATA_DIR / "quota_used.txt"


def _read_quota() -> int:
    if QUOTA_FILE.exists():
        try:
            return int(QUOTA_FILE.read_text().strip())
        except Exception:
            return 0
    return 0


def _write_quota(n: int) -> None:
    QUOTA_FILE.write_text(str(n))


def quota_used() -> int:
    return _read_quota()


def _increment_quota(amount: int = 1) -> None:
    _write_quota(_read_quota() + amount)


def request(endpoint: str, method: str = "GET", params: Optional[Dict[str, Any]] = None,
            body: Optional[Dict[str, Any]] = None, max_retries: int = 4) -> Union[List, Dict]:
    """
    Запрос к MPStats API с экспоненциальным backoff.
    endpoint — путь после /api/ (например, 'wb/get/categories').
    Возвращает распарсенный JSON (list или dict).
    """
    url = f"{config.MPSTATS_BASE_URL.rstrip('/')}/{endpoint.lstrip('/')}"
    headers = {
        "X-Mpstats-TOKEN": config.MPSTATS_TOKEN,
        "Content-Type": "application/json",
    }

    delay = 1.0
    last_exc = None
    for attempt in range(max_retries):
        try:
            with httpx.Client(timeout=httpx.Timeout(60.0, connect=10.0)) as client:
                if method.upper() == "GET":
                    r = client.get(url, headers=headers, params=params)
                elif method.upper() == "POST":
                    r = client.post(url, headers=headers, params=params, json=body)
                else:
                    raise ValueError(f"Method {method} not supported")

            if r.status_code == 429:
                print(f"  ⏳ 429 rate-limited, retry in {delay:.1f}s (attempt {attempt+1}/{max_retries})", file=sys.stderr)
                time.sleep(delay)
                delay *= 2
                continue
            if r.status_code in (402, 403):
                raise RuntimeError(f"HTTP {r.status_code} — тариф/токен: {r.text[:200]}")
            if r.status_code >= 500:
                print(f"  ⚠️ HTTP {r.status_code}, retry in {delay:.1f}s", file=sys.stderr)
                time.sleep(delay)
                delay *= 2
                continue

            r.raise_for_status()
            _increment_quota(1)
            return r.json()

        except (httpx.ConnectError, httpx.ReadTimeout, httpx.PoolTimeout) as e:
            last_exc = e
            print(f"  ⚠️ network error: {type(e).__name__}, retry in {delay:.1f}s", file=sys.stderr)
            time.sleep(delay)
            delay *= 2
        except json.JSONDecodeError as e:
            last_exc = e
            print(f"  ⚠️ JSON decode error (HTTP {r.status_code}), body[:200]={r.text[:200]}", file=sys.stderr)
            time.sleep(delay)
            delay *= 2

    raise RuntimeError(f"Failed after {max_retries} retries: {last_exc}")


def save_raw(obj, filename: str) -> Path:
    """Сохраняет объект в data/raw/<filename>.json."""
    path = config.RAW_DIR / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    return path
