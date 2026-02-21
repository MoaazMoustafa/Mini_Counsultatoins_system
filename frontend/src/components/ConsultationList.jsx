import { useEffect, useState } from "react";
import { Table, Pagination, Spinner, Alert, Form } from "react-bootstrap";
import api from "../api/client";

export default function ConsultationList({ refresh, onSelect }) {
  const [consultations, setConsultations] = useState([]);
  const [patients, setPatients] = useState([]);
  const [patientFilter, setPatientFilter] = useState("");
  const [page, setPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const pageSize = 10;
  const totalPages = Math.ceil(total / pageSize);

  useEffect(() => {
    api.get("/patients/", { params: { page_size: 100 } }).then(({ data }) => {
      setPatients(data.results);
    });
  }, [refresh]);

  useEffect(() => {
    setPage(1);
  }, [patientFilter]);

  useEffect(() => {
    fetchConsultations();
  }, [page, patientFilter, refresh]);

  const fetchConsultations = async () => {
    setLoading(true);
    setError("");
    try {
      const params = { page };
      if (patientFilter) params.patient = patientFilter;
      const { data } = await api.get("/consultations/", { params });
      setConsultations(data.results);
      setTotal(data.count);
    } catch {
      setError("Failed to load consultations.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Form.Group className="mb-3" style={{ maxWidth: 250 }}>
        <Form.Label>Filter by Patient</Form.Label>
        <Form.Select
          value={patientFilter}
          onChange={(e) => setPatientFilter(e.target.value)}
        >
          <option value="">All Patients</option>
          {patients.map((p) => (
            <option key={p.id} value={p.id}>
              {p.full_name}
            </option>
          ))}
        </Form.Select>
      </Form.Group>

      {loading && <Spinner animation="border" />}
      {error && <Alert variant="danger">{error}</Alert>}

      {!loading && !error && (
        <Table striped bordered hover size="sm">
          <thead>
            <tr>
              <th>ID</th>
              <th>Patient</th>
              <th>Symptoms</th>
              <th>Diagnosis</th>
              <th>Created</th>
              <th>AI Summary</th>
            </tr>
          </thead>
          <tbody>
            {consultations.map((c) => (
              <tr
                key={c.id}
                onClick={() => onSelect?.(c)}
                style={{ cursor: "pointer" }}
              >
                <td>{c.id}</td>
                <td>{c.patient?.full_name}</td>
                <td>{c.symptoms.substring(0, 50)}</td>
                <td>{c.diagnosis?.substring(0, 50) || "—"}</td>
                <td>{new Date(c.created_at).toLocaleDateString()}</td>
                <td>{c.ai_summary ? "Yes" : "No"}</td>
              </tr>
            ))}
            {consultations.length === 0 && (
              <tr>
                <td colSpan={6} className="text-center text-muted">
                  No consultations found.
                </td>
              </tr>
            )}
          </tbody>
        </Table>
      )}

      {totalPages > 1 && (
        <Pagination size="sm">
          <Pagination.Prev
            disabled={page <= 1}
            onClick={() => setPage((p) => p - 1)}
          />
          {[...Array(totalPages)].map((_, i) => (
            <Pagination.Item
              key={i + 1}
              active={page === i + 1}
              onClick={() => setPage(i + 1)}
            >
              {i + 1}
            </Pagination.Item>
          ))}
          <Pagination.Next
            disabled={page >= totalPages}
            onClick={() => setPage((p) => p + 1)}
          />
        </Pagination>
      )}
    </>
  );
}
