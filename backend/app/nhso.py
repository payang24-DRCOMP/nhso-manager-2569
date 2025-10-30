import os, requests
from fastapi import HTTPException

TOKEN = os.getenv("NHSO_TOKEN")
BASE = os.getenv("NHSO_API_URL")

def authen_confirm(hn: str, cid: str):
    url = f"{BASE}/authen/confirm"
    payload = {"hn": hn, "cid": cid}
    headers = {"Authorization": f"Bearer {TOKEN}"}
    r = requests.post(url, json=payload, headers=headers, timeout=10)
    if r.status_code != 200:
        raise HTTPException(502, "NHSO Authen Failed")
    return r.json()

def zero_c_validate(items: list):
    url = f"{BASE}/w305/validate"
    headers = {"Authorization": f"Bearer {TOKEN}"}
    r = requests.post(url, json={"items": items}, headers=headers)
    return r.json() if r.status_code == 200 else {"invalid": len(items)}

def close_right(hn: str, method: str = "THAID"):
    url = f"{BASE}/authen/close"
    payload = {"hn": hn, "method": method}
    headers = {"Authorization": f"Bearer {TOKEN}"}
    r = requests.post(url, json=payload, headers=headers)
    return r.json()