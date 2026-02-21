import { Link } from "react-router-dom";
import { Navbar as BsNavbar, Nav, Container, Button } from "react-bootstrap";
import { useAuth } from "../context/AuthContext";

export default function Navbar() {
  const { token, logout } = useAuth();

  return (
    <BsNavbar bg="dark" variant="dark" expand="sm" className="mb-4">
      <Container>
        <BsNavbar.Brand as={Link} to="/">
          Consultation Manager
        </BsNavbar.Brand>
        <BsNavbar.Toggle />
        <BsNavbar.Collapse>
          {token && (
            <Nav className="me-auto">
              <Nav.Link as={Link} to="/patients">
                Patients
              </Nav.Link>
              <Nav.Link as={Link} to="/consultations">
                Consultations
              </Nav.Link>
            </Nav>
          )}
          <Nav className="ms-auto">
            {token ? (
              <Button variant="outline-light" size="sm" onClick={logout}>
                Logout
              </Button>
            ) : (
              <>
                <Nav.Link as={Link} to="/login">
                  Login
                </Nav.Link>
                <Nav.Link as={Link} to="/register">
                  Register
                </Nav.Link>
              </>
            )}
          </Nav>
        </BsNavbar.Collapse>
      </Container>
    </BsNavbar>
  );
}
