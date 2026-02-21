import { useState } from "react";
import { Container, Row, Col } from "react-bootstrap";
import PatientList from "../components/PatientList";
import PatientForm from "../components/PatientForm";

export default function PatientsPage() {
  const [refresh, setRefresh] = useState(0);

  return (
    <Container>
      <h2 className="mb-3">Patients</h2>
      <Row>
        <Col md={8}>
          <PatientList refresh={refresh} />
        </Col>
        <Col md={4}>
          <h5>New Patient</h5>
          <PatientForm onCreated={() => setRefresh((r) => r + 1)} />
        </Col>
      </Row>
    </Container>
  );
}
