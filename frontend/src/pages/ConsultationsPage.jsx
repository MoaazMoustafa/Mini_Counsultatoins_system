import { useState } from "react";
import { Container, Row, Col } from "react-bootstrap";
import ConsultationList from "../components/ConsultationList";
import ConsultationForm from "../components/ConsultationForm";
import ConsultationDetail from "../components/ConsultationDetail";

export default function ConsultationsPage() {
  const [refresh, setRefresh] = useState(0);
  const [selected, setSelected] = useState(null);

  return (
    <Container>
      <h2 className="mb-3">Consultations</h2>
      <Row>
        <Col md={8}>
          <ConsultationList
            refresh={refresh}
            onSelect={(c) => setSelected(c)}
          />
        </Col>
        <Col md={4}>
          <h5>New Consultation</h5>
          <ConsultationForm onCreated={() => setRefresh((r) => r + 1)} />
        </Col>
      </Row>
      {selected && (
        <ConsultationDetail
          consultation={selected}
          onClose={() => setSelected(null)}
          onUpdated={() => setRefresh((r) => r + 1)}
        />
      )}
    </Container>
  );
}
