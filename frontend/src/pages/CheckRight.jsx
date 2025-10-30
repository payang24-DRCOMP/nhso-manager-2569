import { useState } from "react";

export default function CheckRight() {
  const [hn, setHn] = useState("");
  const [res, setRes] = useState(null);

  const check = async () => {
    const r = await fetch("http://localhost:8000/check-right", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({hn})
    });
    setRes(await r.json());
  };

  return (
    <div>
      <h2>ตรวจสอบสิทธิ</h2>
      <input placeholder="HN" value={hn} onChange={e=>setHn(e.target.value)} />
      <button onClick={check}>ตรวจสอบ</button>
      {res && <pre>{JSON.stringify(res, null, 2)}</pre>}
    </div>
  );
}