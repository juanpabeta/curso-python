from datetime import datetime
import pytest
from app.clients.services import register_client
from app.core.domain_error import ValidationError


class MemoryClients:
    def add(self, *args):
        return args


def test_client_requires_name_and_phone():
    with pytest.raises(ValidationError):
        register_client(MemoryClients(), " ", "300", None, datetime.now())
