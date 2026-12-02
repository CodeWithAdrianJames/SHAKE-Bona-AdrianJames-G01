"""
Synthetic multi-page vector service contracts built with PyMuPDF.

Shared by the end-to-end pipeline tests (`MultiPageVectorPdfPipelineTests`) and
the `seed_demo` management command, so demo data always goes through the same
ingest -> extract -> map -> persist path that the tests verify.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import pymupdf

RATE_HEADER = ["Destination", "Destination Via", "Term", "Cur", "20'", "40'", "40HC", "45'"]
ARB_HEADER = ["Point", "Via", "Term", "Cur", "20'", "40'", "40HC", "45'"]
_PDF_COLUMN_X = [40, 140, 240, 300, 345, 410, 475, 535, 572]
_PDF_ROW_HEIGHT = 18


@dataclass(frozen=True)
class VectorContractSpec:
    """
    Content of a 3-page vector service contract. The defaults are the SAV0412N25
    fixture asserted by the multi-page pipeline tests.

      - p1: contract headers + base rate table whose last row is split vertically
            across the page break (its 40HC/45' rates continue on p2).
      - p2: repeated running header, repeated rate header row, the orphan
            continuation line, more rate rows, then the ORIGIN ARBITRARIES table.
      - p3: DESTINATION ARBITRARIES table.
    Every page also carries a "Page N of 3" footer.
    """

    contract_number: str = "SAV0412N25"
    carrier_clause: str = (
        'This contract is made with MSC (hereinafter called "Mediterranean Shipping Company").'
    )
    effective_date_label: str = "01 Jul, 2025"
    trade_scope: str = "NORTH AMERICA - ASIA (WB)"
    commodity: str = "Electronics and Machinery Parts"
    origin: str = "SAVANNAH"
    page1_rates: list[list[str]] = field(
        default_factory=lambda: [
            ["SHANGHAI", "", "CY", "USD", "1000", "1200", "1250", "1500"],
            ["NINGBO", "", "CY", "USD", "1010", "1210", "1260", "1510"],
            ["QINGDAO", "", "CY", "USD", "1020", "1220", "1270", "1520"],
            ["YANTIAN", "", "CY", "USD", "1200", "1500", "", ""],
        ]
    )
    page2_rates: list[list[str]] = field(
        default_factory=lambda: [
            ["", "", "", "", "", "", "1500", "1900"],
            ["KAOHSIUNG", "", "CY", "USD", "1100", "1300", "1300", "1600"],
            ["HONG KONG", "", "CY", "USD", "900", "1100", "1100", "1400"],
        ]
    )
    rate_validity: str = "valid from 20250701 to 20250930"
    origin_arbitraries: list[list[str]] = field(
        default_factory=lambda: [
            ["ATLANTA", "SAVANNAH", "CY RAIL", "USD", "450", "525", "525", "600"],
            ["CHARLOTTE", "SAVANNAH", "CY TRUCK", "USD", "380", "420", "420", ""],
        ]
    )
    destination_arbitraries: list[list[str]] = field(
        default_factory=lambda: [
            ["CHONGQING", "SHANGHAI", "CY BARGE", "USD", "300", "350", "350", ""],
        ]
    )
    arbitrary_validity: str = "valid 2025-07-01 to 2026-06-30"

    @property
    def file_name(self) -> str:
        return f"{self.contract_number}_Contract.pdf"


def _draw_ruled_table(page, top: float, rows: list[list[str]]) -> float:
    """Draw a vector table with ruling lines (detectable by PyMuPDF and OpenDataLoader)."""
    for row_idx, row in enumerate(rows):
        for col_idx, text in enumerate(row):
            if text:
                page.insert_text(
                    (_PDF_COLUMN_X[col_idx] + 3, top + row_idx * _PDF_ROW_HEIGHT + 13),
                    text,
                    fontsize=9,
                )
    bottom = top + len(rows) * _PDF_ROW_HEIGHT
    for row_idx in range(len(rows) + 1):
        y = top + row_idx * _PDF_ROW_HEIGHT
        page.draw_line((_PDF_COLUMN_X[0], y), (_PDF_COLUMN_X[-1], y), width=0.6)
    for x in _PDF_COLUMN_X:
        page.draw_line((x, top), (x, bottom), width=0.6)
    return bottom


def build_vector_contract_pdf(spec: VectorContractSpec | None = None) -> bytes:
    """Render `spec` (default: the SAV0412N25 fixture) as an in-memory vector PDF."""
    spec = spec or VectorContractSpec()
    doc = pymupdf.open()

    def text_line(page, y: float, text: str, size: float = 10) -> float:
        page.insert_text((40, y), text, fontsize=size)
        return y + 30

    def page_furniture(page, number: int) -> None:
        page.insert_text(
            (40, 30), f"Confidential Service Contract {spec.contract_number}", fontsize=8
        )
        page.insert_text((40, 770), f"Page {number} of 3", fontsize=8)

    page1 = doc.new_page(width=612, height=792)
    page_furniture(page1, 1)
    y = 70
    y = text_line(page1, y, f"SERVICE CONTRACT NO. {spec.contract_number}")
    y = text_line(page1, y, spec.carrier_clause)
    y = text_line(page1, y, f"Effective Date {spec.effective_date_label}")
    y = text_line(page1, y, f"[{spec.trade_scope}]")
    y = text_line(page1, y, f"COMMODITY: {spec.commodity};")
    y = text_line(page1, y, f"ORIGIN: {spec.origin}")
    _draw_ruled_table(page1, y + 4, [RATE_HEADER, *spec.page1_rates])

    page2 = doc.new_page(width=612, height=792)
    page_furniture(page2, 2)
    y = _draw_ruled_table(page2, 60, [RATE_HEADER, *spec.page2_rates])
    y = text_line(page2, y + 20, spec.rate_validity)
    y = text_line(page2, y + 10, "6-3. ORIGIN ARBITRARIES")
    y = _draw_ruled_table(page2, y + 4, [ARB_HEADER, *spec.origin_arbitraries])
    text_line(page2, y + 20, spec.arbitrary_validity)

    page3 = doc.new_page(width=612, height=792)
    page_furniture(page3, 3)
    y = text_line(page3, 70, "6-4. DESTINATION ARBITRARIES")
    y = _draw_ruled_table(page3, y + 4, [ARB_HEADER, *spec.destination_arbitraries])
    text_line(page3, y + 20, spec.arbitrary_validity)

    pdf_bytes = doc.tobytes()
    doc.close()
    return pdf_bytes
