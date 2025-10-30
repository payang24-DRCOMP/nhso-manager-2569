import { useState } from "react";

export default function Report() {
  const [start, setStart] = useState("");
  const [end, setEnd] = useState("");
  const [report, setReport] = useState(null);

  const fetchReport = async (type) => {
    const res = await fetch(`http://localhost:8000/report/${type}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ start_date: start, end_date: end })
    });
    setReport(await res.json());
  };

  return (
    <div>
      <h2>รายงานตามช่วงเวลา</h2>
      <input type="date" value={start} onChange={e => setStart(e.target.value)} />
      <input type="date" value={end} onChange={e => setEnd(e.target.value)} />
      <button onClick={() => fetchReport("ar-aging")}>ลูกหนี้</button>
      <button onClick={() => fetchReport("zero-c")}>ZERO C</button>

      {report && <pre>{JSON.stringify(report, null, 2)}</pre>}
    </div>
  );
}