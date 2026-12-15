"""Claim decomposition and groundedness verification for hallucination detection."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import re

STOPWORDS = {
    "the", "a", "an", "is", "are", "was", "were", "in", "on", "at", "to", "for",
    "of", "and", "or", "by", "with", "that", "this", "it", "as", "from", "be",
}


def split_claims(response: str) -> list[str]:
    if not response or not response.strip():
        return []
    parts = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", response.strip()) if s.strip()]
    return [p for p in parts if len(p.split()) >= 3]


def _content_tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOPWORDS and len(t) > 1}


def _extract_numbers(text: str) -> set[str]:
    return set(re.findall(r"\b\d+(?:\.\d+)?%?\b", text))


@dataclass
class ClaimAudit:
    claim: str
    status: str  # "SUPPORTED", "NUMERIC_MISMATCH", "UNSUPPORTED"
    best_overlap: float
    matched_source_index: int | None


@dataclass
class GroundednessReport:
    total_claims: int
    supported_claims: int
    hallucinated_claims: int
    groundedness_rate: float
    audits: list[ClaimAudit]

    def to_dict(self) -> dict:
        return {
            "total_claims": self.total_claims,
            "supported_claims": self.supported_claims,
            "hallucinated_claims": self.hallucinated_claims,
            "groundedness_rate": self.groundedness_rate,
            "audits": [asdict(a) for a in self.audits],
        }


def verify_groundedness(response: str, source_chunks: list[str], min_overlap: float = 0.45) -> GroundednessReport:
    if not source_chunks:
        raise ValueError("source_chunks must be non-empty")
    claims = split_claims(response)
    if not claims:
        return GroundednessReport(0, 0, 0, 0.0, [])

    source_tokens_list = [_content_tokens(s) for s in source_chunks]
    source_numbers_list = [_extract_numbers(s) for s in source_chunks]

    audits: list[ClaimAudit] = []
    supported = 0

    for claim in claims:
        c_tokens = _content_tokens(claim)
        c_nums = _extract_numbers(claim)
        best_score = 0.0
        best_idx: int | None = None
        for idx, s_tokens in enumerate(source_tokens_list):
            if not c_tokens:
                continue
            score = len(c_tokens & s_tokens) / len(c_tokens)
            if score > best_score:
                best_score = score
                best_idx = idx

        if best_idx is not None and best_score >= min_overlap:
            if c_nums and not c_nums.issubset(source_numbers_list[best_idx]):
                status = "NUMERIC_MISMATCH"
            else:
                status = "SUPPORTED"
                supported += 1
        else:
            status = "UNSUPPORTED"

        audits.append(
            ClaimAudit(
                claim=claim,
                status=status,
                best_overlap=round(best_score, 3),
                matched_source_index=best_idx,
            )
        )

    total = len(claims)
    rate = round(supported / total, 4) if total else 0.0
    return GroundednessReport(
        total_claims=total,
        supported_claims=supported,
        hallucinated_claims=total - supported,
        groundedness_rate=rate,
        audits=audits,
    )
