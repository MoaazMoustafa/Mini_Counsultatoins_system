import { useState } from "react";
import { Modal, Button, Alert, Spinner } from "react-bootstrap";
import api from "../api/client";

export default function ConsultationDetail({ consultation, onClose, onUpdated }) {
  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState(consultation?.ai_summary || "");
  const [error, setError] = useState("");

  if (!consultation) return null;

  const handleGenerate = async () => {
    setLoading(true);
    setError("");
    try {
      const { data } = await api.post(
        `/consultations/${consultation.id}/generate-summary/`
      );
      setSummary(data.ai_summary);
      onUpdated?.();
    } catch {
      setError("Failed to generate summary.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Modal show onHide={onClose} size="lg">
      <Modal.Header closeButton>
        <Modal.Title>Consultation #{consultation.id}</Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <p>
          <strong>Patient:</strong> {consultation.patient?.full_name}
        </p>
        <p>
          <strong>Date:</strong>{" "}
          {new Date(consultation.created_at).toLocaleString()}
        </p>
        <p>
          <strong>Symptoms:</strong> {consultation.symptoms}
        </p>
        <p>
          <strong>Diagnosis:</strong> {consultation.diagnosis || "—"}
        </p>
        <hr />
        <h6>AI Summary</h6>
        {error && <Alert variant="danger">{error}</Alert>}
        {summary ? (
          <pre style={{ whiteSpace: "pre-wrap", background: "#f8f9fa", padding: "1rem", borderRadius: "4px" }}>
            {summary}
          </pre>
        ) : (
          <p className="text-muted">No summary generated yet.</p>
        )}
      </Modal.Body>
      <Modal.Footer>
        <Button
          variant="primary"
          onClick={handleGenerate}
          disabled={loading}
        >
          {loading ? (
            <>
              <Spinner size="sm" className="me-2" />
              Generating...
            </>
          ) : (
            "Generate AI Summary"
          )}
        </Button>
        <Button variant="secondary" onClick={onClose}>
          Close
        </Button>
      </Modal.Footer>
    </Modal>
  );
}
