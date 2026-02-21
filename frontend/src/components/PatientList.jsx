import { useEffect, useState } from "react";
import { Table, Pagination, Spinner, Alert } from "react-bootstrap";
import api from "../api/client";

export default function PatientList({ refresh }) {
  const [patients, setPatients] = useState([]);
  const [page, setPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const pageSize = 10;
  const totalPages = Math.ceil(total / pageSize);

  useEffect(() => {
    fetchPatients();
  }, [page, refresh]);

  const fetchPatients = async () => {
    setLoading(true);
    setError("");
    try {
      const { data } = await api.get("/patients/", { params: { page } });
      setPatients(data.results);
      setTotal(data.count);
    } catch {
      setError("Failed to load patients.");
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <Spinner animation="border" />;
  if (error) return <Alert variant="danger">{error}</Alert>;

  return (
    <>
      <Table striped bordered hover size="sm">
        <thead>
          <tr>
            <th>ID</th>
            <th>Full Name</th>
            <th>Date of Birth</th>
            <th>Email</th>
          </tr>
        </thead>
        <tbody>
          {patients.map((p) => (
            <tr key={p.id}>
              <td>{p.id}</td>
              <td>{p.full_name}</td>
              <td>{p.date_of_birth}</td>
              <td>{p.email}</td>
            </tr>
          ))}
          {patients.length === 0 && (
            <tr>
              <td colSpan={4} className="text-center text-muted">
                No patients found.
              </td>
            </tr>
          )}
        </tbody>
      </Table>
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
