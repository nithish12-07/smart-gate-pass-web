"""Idempotent demo account seeding for local USE_MONGOMOCK development mode."""
from __future__ import annotations

import logging

from apps.accounts.constants import ROLE_HOD, ROLE_PRINCIPAL, ROLE_SECURITY
from apps.accounts.services import _provision_student_records, create_staff_account
from common.utils import utc_now
from database.repositories.user_repository import UserRepository

logger = logging.getLogger(__name__)

LOCAL_DEMO_STAFF = (
    {
        "role": ROLE_HOD,
        "email": "hod@igce.edu",
        "full_name": "Dr. Aravind Kumar (HOD)",
        "password": "HodPass123",
        "department": "CSE",
        "staff_code": "STAFF-HOD-001",
        "designation": "Head of Department",
    },
    {
        "role": ROLE_PRINCIPAL,
        "email": "principal@igce.edu",
        "full_name": "Dr. Meenakshi Sundaram (Principal)",
        "password": "PrincipalPass123",
        "staff_code": "STAFF-PRIN-001",
        "designation": "Principal",
    },
    {
        "role": ROLE_SECURITY,
        "email": "security@igce.edu",
        "full_name": "Ramesh Security",
        "password": "SecurityPass123",
        "staff_code": "STAFF-SEC-001",
        "designation": "Main Gate Security",
    },
)

LOCAL_DEMO_STUDENTS = (
    {
        "email": "student@igce.edu",
        "password": "StudentPass123",
        "full_name": "Nithish Student",
        "student_code": "IGCE-CSE-001",
        "department": "CSE",
        "academic_year": "3",
        "phone": "9876543210",
        "hostel_or_residence": "Day Scholar",
        "guardian_contact": "9876501234",
    },
)


def ensure_demo_accounts() -> None:
    """Seed local demo accounts for each portal role if not already present."""
    for staff in LOCAL_DEMO_STAFF:
        if UserRepository.find_by_email(staff["email"]) is None:
            create_staff_account(**staff)

    now = utc_now()
    for student in LOCAL_DEMO_STUDENTS:
        if UserRepository.find_by_email(student["email"]) is None:
            _provision_student_records(student, now=now)

    logger.info("Seeded local demo accounts for USE_MONGOMOCK mode.")
