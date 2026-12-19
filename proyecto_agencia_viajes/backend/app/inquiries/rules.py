"""Reglas puras de transición de etapa de una consulta."""

from enum import Enum

from app.core.domain_error import ConflictError


class InquiryStage(str, Enum):
    """Etapas internas de una consulta."""

    NEW = "NEW"
    FOLLOWING_UP = "FOLLOWING_UP"
    WON = "WON"
    LOST = "LOST"


NEXT_STAGES: dict[InquiryStage, tuple[InquiryStage, ...]] = {
    InquiryStage.NEW: (InquiryStage.FOLLOWING_UP, InquiryStage.LOST),
    InquiryStage.FOLLOWING_UP: (InquiryStage.WON, InquiryStage.LOST),
    InquiryStage.WON: (),
    InquiryStage.LOST: (),
}


def allowed_next_stages(stage: InquiryStage) -> tuple[InquiryStage, ...]:
    """Devuelve las transiciones permitidas desde una etapa."""
    return NEXT_STAGES[stage]


def advance_stage(current: InquiryStage, target: InquiryStage) -> InquiryStage:
    """Valida y devuelve la nueva etapa o eleva un conflicto."""
    if target not in allowed_next_stages(current):
        raise ConflictError("La transición de etapa no está permitida.")
    return target


def advance(inquiry, target: InquiryStage):
    """Compatibilidad de dominio para aplicar una transición a una entidad ORM."""
    inquiry.stage = advance_stage(InquiryStage(inquiry.stage or InquiryStage.NEW), target)
    return inquiry


def conversion_rate(won: int, lost: int) -> float:
    """Calcula la conversión sin división por cero."""
    return won / (won + lost) * 100 if won + lost else 0
