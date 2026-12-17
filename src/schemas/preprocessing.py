"""Pydantic v2 response schemas for the preprocessing (vendor normalization) endpoint."""

from typing import Dict, List, Optional

from pydantic import BaseModel

from src.schemas.intake import SnapshotInfo


class VendorOverridesRequest(BaseModel):
    """Request body for applying manual vendor overrides."""
    vendor_overrides: Dict[str, str] = {}


class NormalizationEntrySchema(BaseModel):
    original_vendor:       str
    normalized_vendor:     str
    matched_to:            Optional[str]
    match_source:          str            # "preprocessing" | "nlp" | "ai"
    similarity_score:      Optional[float]
    ai_confidence_score:   Optional[float]
    vendor_normalized_key: str = ""       # actual Vendor_Normalized key in the DataFrame


class NormalizationSummary(BaseModel):
    total_unique_gl_vendors: int
    tier1_count:             int     # resolved by deterministic preprocessing
    tier2_count:             int     # resolved by NLP fuzzy matching
    tier3_count:             int     # sent to AI vendor resolution
    threshold_used:          float   # nlp_threshold value used (0.0–1.0)
    alias_version:           str     # version tag of the alias configuration


class PreprocessingResponse(BaseModel):
    session_id:               str
    state:                    str
    normalization_summary:    NormalizationSummary
    vendor_normalization_map: List[NormalizationEntrySchema]
    unmatched_sub_vendors:    List[str] = []
    unmatched_sub_normalized: Dict[str, str] = {}
    # Normalized vendor distributions (keyed by Vendor_Normalized, top 15)
    gl_normalized_vendor_row_distribution: Dict[str, int]   = {}
    gl_normalized_vendor_amt_distribution: Dict[str, float] = {}
    sl_normalized_vendor_row_distribution: Dict[str, int]   = {}
    sl_normalized_vendor_amt_distribution: Dict[str, float] = {}
    snapshot:                 SnapshotInfo
