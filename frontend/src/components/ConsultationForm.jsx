import { useEffect, useState } from "react";
import { Form, Button, Alert } from "react-bootstrap";
import api from "../api/client";

export default function ConsultationForm({ onCreated }) {
  const [patients, setPatients] = useState([]);
  const [patientId, setPatientId] = useState("");
  const [symptoms, setSymptoms] = useState("");
  const [diagnosis, setDiagnosis] = useState("");
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  useEffect(() => {
    api.get("/patients/", { params: { page_size: 100 } }).then(({ data }) => {
      setPatients(data.results);
    });
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess("");
    try {
      await api.post("/consultations/", {
        patient: patientId,
        symptoms,
        diagnosis,
      });
      setSuccess("Consultation created successfully.");
      setPatientId("");
      setSymptoms("");
      setDiagnosis("");
      onCreated?.();
    } catch (err) {
      const data = err.response?.data;
      if (data) {
        setError(Object.values(data).flat().join(" "));
      } else {
        setError("Failed to create consultation.");
      }
    }
  };

  return (
    <Form onSubmit={handleSubmit}>
      {error && <Alert variant="danger">{error}</Alert>}
      {success && <Alert variant="success">{success}</Alert>}
      <Form.Group className="mb-2">
        <Form.Label>Patient</Form.Label>
        <Form.Select
          value={patientId}
          onChange={(e) => setPatientId(e.target.value)}
          required
        >
          <option value="">Select a patient...</option>
          {patients.map((p) => (
            <option key={p.id} value={p.id}>
              {p.full_name}
            </option>
          ))}
        </Form.Select>
      </Form.Group>
      <Form.Group className="mb-2">
        <Form.Label>Symptoms</Form.Label>
        <Form.Control
          as="textarea"
          rows={3}
          value={symptoms}
          onChange={(e) => setSymptoms(e.target.value)}
          required
        />
      </Form.Group>
      <Form.Group className="mb-2">
        <Form.Label>Diagnosis (optional)</Form.Label>
        <Form.Control
          as="textarea"
          rows={2}
          value={diagnosis}
          onChange={(e) => setDiagnosis(e.target.value)}
        />
      </Form.Group>
      <Button type="submit" className="mt-2">
        Create Consultation
      </Button>
    </Form>
  );
}
