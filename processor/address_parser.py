import re


def normalize_state(state):
    if not state:
        return None

    state = state.strip().lower()

    state_map = {
        "delhi": "Delhi",
        "new delhi": "Delhi",
        "uttar pradesh": "Uttar Pradesh",
        "up": "Uttar Pradesh",
        "haryana": "Haryana",
    }

    return state_map.get(state, state.title())


def extract_pincode(address):
    if not address:
        return None

    match = re.search(r"\b\d{6}\b", address)
    return match.group(0) if match else None


def parse_address(address):
    """
    Extract:
    - locality
    - city
    - state
    - pincode
    """

    if not address or not isinstance(address, str):
        return None, None, None, None

    address = address.strip()

    # Extract pincode first
    pincode = extract_pincode(address)

    parts = [p.strip() for p in address.split(",") if p.strip()]

    locality = None
    city = None
    state = None

    # Try structured backward extraction
    if len(parts) >= 1:
        last_part = parts[-1]

        # Example: Delhi-110026 or Uttar Pradesh
        state_candidate = re.sub(r"\d{6}", "", last_part).replace("-", "").strip()
        state = normalize_state(state_candidate)

    if len(parts) >= 2:
        city = parts[-2]

    if len(parts) >= 3:
        locality = parts[-3]

    return locality, city, state, pincode
