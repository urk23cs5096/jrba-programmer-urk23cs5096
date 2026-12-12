import math


class InvalidStatusError(Exception):
    """Raised when an invalid parcel status change is attempted."""
    pass

# AI-assisted (ChatGPT), checked by me.

class Parcel:
    """Base class representing a courier parcel."""

    def __init__(self, parcel_id, sender, destination, weight_kg):

        # Validate parcel ID
        if (
            not isinstance(parcel_id, str)
            or len(parcel_id) != 7
            or not parcel_id.startswith("VPS")
            or not parcel_id[3:].isdigit()
        ):
            raise ValueError("Parcel ID must be VPS followed by exactly 4 digits")

        # Validate sender
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender cannot be empty")

        # Validate destination
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination cannot be empty")

        # Validate weight
        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("Weight must be a number")

        if not (0 < weight_kg <= 30):
            raise ValueError("Weight must be greater than 0 and at most 30 kg")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg

        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Return weight rounded up to the next whole kg."""
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        """Calculate the charge in the appropriate parcel subclass."""
        raise NotImplementedError("Subclasses must implement charge()")

    def advance(self):
        """Move the parcel to its next delivery status."""

        transitions = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED"
        }

        if self.status not in transitions:
            raise InvalidStatusError(
                f"Cannot advance parcel from {self.status}"
            )

        self.status = transitions[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        """Mark an eligible parcel as returned."""

        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError(
                f"Cannot return parcel from {self.status}"
            )

        self.status = "RETURNED"
        self.history.append(self.status)

    def to_dict(self):
        """Return parcel information as a dictionary."""

        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge()
        }

    def __repr__(self):
        """Return a readable representation of the parcel."""

        return (
            f"{self.__class__.__name__}("
            f"'{self.parcel_id}', "
            f"'{self.destination}', "
            f"{self.weight_kg} kg, "
            f"{self.status})"
        )

    # AI-assisted (ChatGPT), checked by me.

class StandardParcel(Parcel):
    """Represents a standard delivery parcel."""

    service = "standard"

    def charge(self):
        """Calculate standard delivery charge."""
        return 40 + (20 * self.billable_kg())

    # AI-assisted (ChatGPT), checked by me.

class ExpressParcel(Parcel):
    """Represents an express delivery parcel."""

    service = "express"

    def charge(self):
        """Calculate express delivery charge."""
        return 60 + (30 * self.billable_kg())

    # AI-assisted (ChatGPT), checked by me.

class FragileParcel(StandardParcel):
    """Represents a fragile parcel with an extra handling fee."""

    service = "fragile"

    def charge(self):
        """Calculate standard charge plus fragile handling fee."""
        return super().charge() + 25

    # AI-assisted (ChatGPT), checked by me.

def make_parcel(parcel_id, sender, destination, weight_kg, service):
    """Create and return a parcel of the requested service."""

    original_service = service

    if not isinstance(service, str):
        raise ValueError(f"Unknown service: {original_service}")

    service = service.strip().lower()

    parcel_classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel
    }

    if service not in parcel_classes:
        raise ValueError(f"Unknown service: {original_service}")

    parcel_class = parcel_classes[service]

    return parcel_class(
        parcel_id,
        sender,
        destination,
        weight_kg
    )

# AI-assisted (ChatGPT), checked by me.

class Hub:
    """Manage parcels belonging to a courier hub."""

    def __init__(self, name):
        self.name = name
        self._parcels = {}

    def add(self, parcel):
        """Add a parcel to the hub."""
        if parcel.parcel_id in self._parcels:
            raise ValueError(
                f"Duplicate parcel id: {parcel.parcel_id}"
            )

        self._parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        """Find a parcel by its ID, or return None."""
        return self._parcels.get(parcel_id)

    def parcels_for(self, destination):
        """Return parcels for a destination in insertion order."""
        return [
            parcel
            for parcel in self._parcels.values()
            if parcel.destination == destination
        ]

    def count_by_status(self):
        """Count parcels grouped by their current status."""
        counts = {}

        for parcel in self._parcels.values():
            counts[parcel.status] = counts.get(parcel.status, 0) + 1

        return counts

    def total_revenue(self):
        """Calculate revenue excluding returned parcels."""
        return sum(
            parcel.charge()
            for parcel in self._parcels.values()
            if parcel.status != "RETURNED"
        )

    def __len__(self):
        """Return the number of parcels in the hub."""
        return len(self._parcels)

    def __iter__(self):
        """Allow iteration over parcels in insertion order."""
        return iter(self._parcels.values())