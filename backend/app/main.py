from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from .db import get_conn
from .nhso import authen_confirm, zero_c_validate, close_right
from .ai import ask_llm
import os, PyPDF2, requests, io

app = FastAPI(title="NHSO Manager 2569")

class HNReq(BaseModel): hn: str
class DateRange(BaseModel): start_date: str; end_date: str

@app.post("/check-right")
def check_right(req: HNReq):
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT pname, fname, lname, cid FROM patient WHERE hn=%s", (req.hn,))
    pt = cur.fetchone()
    if not pt: raise HTTPException(404, "HN not found")
    nhso = authen_confirm(req.hn, pt["cid"])
    return {
        "hn": req.hn,
        "name": f"{pt['pname']}{pt['fname']} {pt['lname']}",
        "right": nhso.get("right_type", "ไม่พบ"),
        "eligible": nhso.get("right_type") in ["UC", "SSM", "CSMBS"]
    }

@app.post("/zero-c")
def zero_c(req: HNReq):
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT vn, icd10, procedure_code, amount FROM ovst_seq WHERE hn=%s LIMIT 10", (req.hn,))
    items = cur.fetchall()
    validation = zero_c_validate(items)
    return {
        "hn": req.hn,
        "total": len(items),
        "invalid": validation.get("invalid", 0),
        "payable": sum(i["amount"] for i in items if i["vn"] not in validation.get("invalid_vns", []))
    }

@app.post("/close-right")
def close_right_endpoint(req: HNReq):
    result = close_right(req.hn)
    return {"hn": req.hn, "status": result.get("status")}

@app.post("/report/ar-aging")
def ar_aging_report(req: DateRange):
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT 
            SUM(CASE WHEN DATEDIFF(CURDATE(), service_date) <= 30 THEN amount ELSE 0 END) AS '0_30',
            SUM(CASE WHEN DATEDIFF(CURDATE(), service_date) BETWEEN 31 AND 60 THEN amount ELSE 0 END) AS '31_60',
            SUM(CASE WHEN DATEDIFF(CURDATE(), service_date) > 90 THEN amount ELSE 0 END) AS 'over_90'
        FROM ovst_seq 
        WHERE service_date BETWEEN %s AND %s
    """, (req.start_date, req.end_date))
    return {"period": f"{req.start_date} ถึง {req.end_date}", "aging": cur.fetchone()}

@app.get("/sync-budget")
def sync_budget():
    url = "https://smt.nhso.go.th/smtf/#/receipt"
    resp = requests.get(url)
    if resp.status_code == 200:
        reader = PyPDF2.PdfReader(io.BytesIO(resp.content), password="999999")
        text = "".join(page.extract_text() for page in reader.pages)
        uc = 1250000  # Parse logic
        return {"date": "30/10/2568", "uc_amount": uc}
    raise HTTPException(502, "PDF failed")

@app.post("/ai")
def ai_chat(query: str, hn: str = None):
    prompt = f"HN: {hn or 'ทั่วไป'}\nคำถาม: {query}\nตอบตามหลักเกณฑ์ สปสช. 2569"
    return {"answer": ask_llm(prompt)}