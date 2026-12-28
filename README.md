# Hospital Appointment Simulation | Python OOP

**[Open live Streamlit demo](https://abhi-hospital-demo.streamlit.app/)** · Try the fictional appointment simulation.

A small, standard-library Python exercise modelling doctors, patients, appointments and simulated consultation fees. It demonstrates object-oriented design and state management in a local command-line example.

**Skills:** Python · Abstract base classes · Inheritance · Polymorphism · Encapsulation · Unit testing

## Interactive Streamlit learning demo

A session-only Streamlit interface demonstrates the existing OOP booking/cancellation and fee formulas with fixed fictional identities. It asks for no personal or health information and has no real bookings, payments or persistence.

Local setup (Python 3.12, as tested):

```bash
python -m pip install -r requirements.txt
streamlit run streamlit_app.py
```

For a free Streamlit Community Cloud deployment, select this repository, branch `main`, entry point `streamlit_app.py`, and Python 3.12. No secrets or paid services are required.

Test the interactive demo locally (including its filter or booking workflow):

```bash
python -m unittest discover -s tests -v
```

## Model

| Class | Role |
| --- | --- |
| `Doctor` | Abstract common contract for fee calculation and specialist type |
| `General_Doctor` | Fixed consultation fee and limited simulated booking capacity |
| `Specialist` | Fee based on experience; availability simplified for the demo |
| `Patient` | Owns appointment list, validates age, books/cancels and calculates bills |
| `Appointment` | Manages the Pending → Confirmed → Cancelled state transition |

Booking a general doctor consumes one available slot; cancellation releases it. An appointment cannot be confirmed or cancelled twice, and patients cannot cancel appointments belonging to another patient.

## Run the demo

No external dependencies, services or accounts are needed.

```bash
python hospital_system.py
```

The included demo creates fictional sample doctors and one sample patient, compares ratings, books and cancels an appointment, and prints a simulated bill.

## Tests

```bash
python -m unittest discover -s tests -v
```

Five unit tests cover fee polymorphism and rating ties, capacity reuse, invalid ages, repeated confirmation and cross-patient cancellation.

## Limitations

This is an in-memory OOP learning exercise, **not a real hospital management or billing system**. It has no persistence, authentication, date-specific calendar logic, clinical data, payment processing or production concurrency controls. The capacity counter represents the demo session; it does not automatically reset by date. All demo identifiers are fictional.

For a next iteration, a real scheduler would need date-level slots, durable storage and transactional concurrency control. Patient privacy and applicable healthcare safeguards would need review before handling real information.
