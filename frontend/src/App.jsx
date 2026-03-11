import { useState } from "react";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function App() {
  const [file, setFile] = useState(null);
  const [email, setEmail] = useState("");
  const [status, setStatus] = useState("");
  const [preview, setPreview] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!file || !email) {
      setStatus("Please choose a file and enter recipient email.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);
    formData.append("recipient_email", email);

    try {
      setLoading(true);
      setStatus("Uploading file and generating summary...");
      setPreview("");

      const response = await fetch(`${API_URL}/api/v1/sales/summary-email`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Something went wrong.");
      }

      setStatus(`Success! Summary sent to ${data.recipient}`);
      setPreview(data.summary_preview || "");
    } catch (error) {
      setStatus(`Error: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>Sales Insight Automator</h1>
        <p className="subtitle">
          Upload a CSV/XLSX file and email an AI-generated executive summary.
        </p>

        <form onSubmit={handleSubmit}>
          <label>Upload file</label>
          <input
            type="file"
            accept=".csv,.xlsx"
            onChange={(e) => setFile(e.target.files[0])}
          />

          <label>Recipient email</label>
          <input
            type="email"
            placeholder="example@company.com"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />

          <button type="submit" disabled={loading}>
            {loading ? "Processing..." : "Generate & Send"}
          </button>
        </form>

        {status && <div className="status">{status}</div>}

        {preview && (
          <div className="preview">
            <h3>Summary Preview</h3>
            <p>{preview}</p>
          </div>
        )}
      </div>
    </div>
  );
}