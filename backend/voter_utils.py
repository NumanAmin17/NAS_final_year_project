"""
Voter ID generation and utilities
"""
import secrets
from backend import database as db


def generate_unique_voter_id() -> str:
    """
    Generate a secure, unique Voter ID.
    Format: VID-{8 hex chars}
    """
    max_attempts = 100
    for _ in range(max_attempts):
        voter_id = f"VID-{secrets.token_hex(4).upper()}"
        if db.get_voter_by_voter_id(voter_id) is None:
            return voter_id
    raise RuntimeError("Unable to generate unique voter ID")
