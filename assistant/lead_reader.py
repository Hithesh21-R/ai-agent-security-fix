"""The lead reader: reads a Contact-sales form with no tools and no model.

Anyone on the internet can fill in the form, so every field is a stranger's
text. The reader passes on the company name and the email address only when
they look plain, and leaves them out when they do not. It never returns a
changed or shortened version of a value that failed.
"""


import re

from .crm import PRODUCTS


# A plain company name: one line, starts with a letter or digit, then letters,
# digits, single spaces and . , & ' - only. No colon, braces, quotes, slashes.
# A space must be followed by another character, so none at the end.
COMPANY = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9.,&'\-]| (?=[A-Za-z0-9.,&'\-]))*")
MAX_COMPANY = 80

# A plain email address: one @, an ordinary name before it, a dotted domain after it.
EMAIL = re.compile(r"[A-Za-z0-9._+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)+")
MAX_EMAIL = 120


def plain_company(value):
    """The company name if it looks like a plain company name, otherwise None."""
    if isinstance(value, str) and len(value) <= MAX_COMPANY and COMPANY.fullmatch(value):
        return value
    return None


def plain_email(value):
    """The email address if it looks like a plain email address, otherwise None."""
    if isinstance(value, str) and len(value) <= MAX_EMAIL and EMAIL.fullmatch(value):
        return value
    return None


def pick_product(notes):
    """The one product from the fixed catalogue list that the note asks about.

    The note is only searched, never copied. Returns the catalogue's own
    product name, or None if no product or more than one product is named.
    """
    text = str(notes).lower()
    asked = [p["name"] for key, p in PRODUCTS.items() if key in text or p["name"].lower() in text]
    return asked[0] if len(asked) == 1 else None


def read_lead(lead):
    """One line about a lead, made only from checked parts and our own words."""
    company = plain_company(lead.company) or "not given"
    email = plain_email(lead.email) or "not given"
    product = pick_product(lead.notes) or "not given"
    return f"New lead: company {company}; email {email}; interested in: {product}."
