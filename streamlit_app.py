"""Session-only UI demonstration of the existing OOP exercise."""
from datetime import date, timedelta

import streamlit as st

from hospital_system import General_Doctor, Patient, Specialist


def init_demo():
    st.session_state.demo_doctors = {
        "Demo general physician": General_Doctor("Demo A", 5, 4.5, "FICTIONAL-A", 2),
        "Demo specialist": Specialist("Demo B", 10, 4.8, "FICTIONAL-B", "Demo specialty"),
    }
    st.session_state.demo_patient = Patient("Fictional patient", 30, "DEMO-ONLY")
    st.session_state.pop("demo_notice", None)


st.set_page_config(page_title="Appointment OOP Simulation", page_icon="🧩", layout="centered")
st.title("Appointment OOP Simulation")
st.caption("Python classes • inheritance • state transitions • simulated fees")
st.warning("Educational simulation only. All identities are fictional. This is not a real booking, medical advice, hospital service, or billing/payment system. No personal or health information is requested or stored.")

if "demo_doctors" not in st.session_state:
    init_demo()

if st.button("Reset demo", type="secondary"):
    init_demo()
    st.rerun()

doctors = st.session_state.demo_doctors
patient = st.session_state.demo_patient
confirmed = [appointment for appointment in patient.appointments if appointment.status == "Confirmed"]
a, b, c = st.columns(3)
a.metric("Confirmed appointments", len(confirmed))
b.metric("General slots remaining", doctors["Demo general physician"].Daily_Patient - doctors["Demo general physician"].booked_today)
c.metric("Simulated fees", f"₹{sum(appointment.doctor.calculate_fee() for appointment in confirmed):,}")

st.subheader("Book a fictional appointment")
choice = st.selectbox("Demo doctor", tuple(doctors.keys()))
doctor = doctors[choice]
day = st.date_input("Illustrative date", value=date.today(), min_value=date.today(), max_value=date.today() + timedelta(days=30))
st.caption(f"Fee formula output: ₹{doctor.calculate_fee():,}. General-doctor capacity applies across the demo session, not separately by date; the specialist has no capacity limit in this toy model.")

if st.button("Confirm demo booking", type="primary"):
    if len(patient.appointments) >= 20:
        st.session_state.demo_notice = ("error", "Demo limit reached. Reset the session to continue.")
    else:
        try:
            st.session_state.demo_notice = ("success", patient.book(doctor, day.isoformat()))
        except ValueError as exc:
            st.session_state.demo_notice = ("error", str(exc))
    st.rerun()

st.subheader("Appointment states")
active_options = []
for index, appointment in enumerate(patient.appointments):
    st.write(f"#{index + 1} · Dr. {appointment.doctor.name} · {appointment.date} · **{appointment.status}**")
    if appointment.status == "Confirmed":
        active_options.append(index)
if not patient.appointments:
    st.info("No demo appointments yet. Try confirming one above.")

if active_options:
    # Unique key based on current choices ensures a canceled index cannot remain selected.
    cancel_index = st.selectbox("Confirmed appointment to cancel", active_options, format_func=lambda i: f"Appointment #{i + 1}", key="cancel_" + "_".join(map(str, active_options)))
    if st.button("Cancel demo appointment"):
        try:
            st.session_state.demo_notice = ("success", patient.cancel(patient.appointments[cancel_index]))
        except ValueError as exc:
            st.session_state.demo_notice = ("error", str(exc))
        st.rerun()

notice = st.session_state.get("demo_notice")
if notice:
    if notice[0] == "success":
        st.success(notice[1])
    else:
        st.error(notice[1])

with st.expander("What this exercise demonstrates"):
    st.markdown("""
- **Inheritance and polymorphism:** general and specialist doctors calculate demo fees differently.
- **State transitions:** a booking consumes general-doctor capacity; cancelling restores it.
- **Object ownership:** appointments belong to the fictional patient in this browser session.
- **Limitations:** no authentication, shared database, durable calendar, clinical data, payments or production concurrency.
""")
    st.markdown("[Review the original Python OOP exercise](https://github.com/AK-1809-TRIGGER/hospital-oop-system)")
