"""
Idempotent demo seed for a fresh deployment (run by build.sh on every Render build).

Ensures the default carriers, one ADMIN and one ENCODER test account, and a few
sample contracts ingested through the real offline pipeline. Existing rows are
never modified: accounts are matched by email (an existing account keeps its
password), and a sample is skipped when its contract number already exists.
"""

from __future__ import annotations

import os

from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management.base import BaseCommand, CommandError

from accounts.models import CustomUser
from contracts.models import ContractMetadata
from contracts.services.pipeline import ensure_default_carriers, ingest_uploaded_files
from contracts.services.sample_contracts import VectorContractSpec, build_vector_contract_pdf

# Test credentials for the demo deployment only. Set the *_PASSWORD environment
# variables to use other passwords when the accounts are first created.
DEMO_ACCOUNTS: tuple[dict[str, str], ...] = (
    {
        "username": "demo_admin",
        "email": "demo.admin@shake.local",
        "password_env": "SHAKE_DEMO_ADMIN_PASSWORD",
        "default_password": "ShakeDemo!Admin2026",
        "role": CustomUser.Role.ADMIN,
        "first_name": "Demo",
        "last_name": "Admin",
        "department": "IT Operations",
    },
    {
        "username": "demo_encoder",
        "email": "demo.encoder@shake.local",
        "password_env": "SHAKE_DEMO_ENCODER_PASSWORD",
        "default_password": "ShakeDemo!Encoder2026",
        "role": CustomUser.Role.ENCODER,
        "first_name": "Demo",
        "last_name": "Encoder",
        "department": "Pricing & Tariff Management",
    },
)

DEMO_CONTRACTS: tuple[VectorContractSpec, ...] = (
    # US East Coast -> Asia westbound (the multi-page pipeline test fixture).
    VectorContractSpec(),
    VectorContractSpec(
        contract_number="SHA0915E26",
        carrier_clause='This contract is made between Maersk A/S (hereinafter called "Maersk").',
        effective_date_label="01 Jan, 2026",
        trade_scope="ASIA - NORTH AMERICA (EB)",
        commodity="Furniture and Household Goods",
        origin="SHANGHAI",
        page1_rates=[
            ["LOS ANGELES", "", "CY", "USD", "1850", "2300", "2300", "2650"],
            ["LONG BEACH", "", "CY", "USD", "1850", "2300", "2300", "2650"],
            ["OAKLAND", "", "CY", "USD", "1950", "2450", "2450", "2800"],
            ["SEATTLE", "", "CY", "USD", "2050", "2550", "", ""],
        ],
        page2_rates=[
            ["", "", "", "", "", "", "2550", "2900"],
            ["TACOMA", "", "CY", "USD", "2050", "2550", "2550", "2900"],
            ["VANCOUVER", "", "CY", "USD", "2100", "2600", "2600", "2950"],
        ],
        rate_validity="valid from 20260101 to 20260331",
        origin_arbitraries=[
            ["SUZHOU", "SHANGHAI", "CY TRUCK", "USD", "180", "240", "240", "280"],
            ["WUHAN", "SHANGHAI", "CY BARGE", "USD", "260", "340", "340", ""],
        ],
        destination_arbitraries=[
            ["CHICAGO", "LOS ANGELES", "CY RAIL", "USD", "1150", "1300", "1300", "1450"],
            ["DALLAS", "LONG BEACH", "CY RAIL", "USD", "980", "1120", "1120", ""],
        ],
        arbitrary_validity="valid 2026-01-01 to 2026-12-31",
    ),
    VectorContractSpec(
        contract_number="MNL1104W26",
        carrier_clause='This contract is made with CMA CGM (hereinafter called "CMA CGM S.A.").',
        effective_date_label="01 Nov, 2026",
        trade_scope="INTRA-ASIA",
        commodity="Frozen Seafood and Processed Foods",
        origin="MANILA",
        page1_rates=[
            ["SINGAPORE", "", "CY", "USD", "420", "640", "660", "780"],
            ["HONG KONG", "", "CY", "USD", "380", "590", "610", "720"],
            ["BUSAN", "", "CY", "USD", "510", "760", "780", "900"],
            ["KOBE", "", "CY", "USD", "560", "820", "", ""],
        ],
        page2_rates=[
            ["", "", "", "", "", "", "840", "960"],
            ["TOKYO", "", "CY", "USD", "590", "860", "880", "1000"],
            ["KEELUNG", "", "CY", "USD", "450", "690", "710", "830"],
        ],
        rate_validity="valid from 20261101 to 20270131",
        origin_arbitraries=[
            ["CEBU", "MANILA", "CY BARGE", "USD", "220", "310", "310", ""],
            ["CLARK", "MANILA", "CY TRUCK", "USD", "160", "230", "230", "260"],
        ],
        destination_arbitraries=[
            ["NAGOYA", "KOBE", "CY TRUCK", "USD", "340", "450", "450", ""],
        ],
        arbitrary_validity="valid 2026-11-01 to 2027-04-30",
    ),
)


class Command(BaseCommand):
    help = (
        "Idempotently seed the default carriers, one ADMIN and one ENCODER test "
        "account, and sample contracts ingested through the offline pipeline."
    )

    def handle(self, *args, **options):
        ensure_default_carriers()
        accounts = [self._ensure_account(spec) for spec in DEMO_ACCOUNTS]
        encoder = next(user for user in accounts if user.is_encoder_role)

        for spec in DEMO_CONTRACTS:
            self._ensure_contract(encoder, spec)

    def _ensure_account(self, spec: dict[str, str]) -> CustomUser:
        user, created = CustomUser.objects.get_or_create(
            email=spec["email"],
            defaults={
                "username": spec["username"],
                "role": spec["role"],
                "first_name": spec["first_name"],
                "last_name": spec["last_name"],
                "department": spec["department"],
            },
        )
        if created:
            user.set_password(
                os.environ.get(spec["password_env"], "").strip() or spec["default_password"]
            )
            user.save(update_fields=["password"])
            self.stdout.write(self.style.SUCCESS(f"Created {user.role} account {user.email}."))
        else:
            self.stdout.write(f"Account {user.email} already exists; left unchanged.")
        return user

    def _ensure_contract(self, encoder: CustomUser, spec: VectorContractSpec) -> None:
        if ContractMetadata.objects.filter(contract_number=spec.contract_number).exists():
            self.stdout.write(f"Contract {spec.contract_number} already exists; skipped.")
            return

        upload = SimpleUploadedFile(
            spec.file_name, build_vector_contract_pdf(spec), content_type="application/pdf"
        )
        outcome = ingest_uploaded_files(encoder, [upload])
        if not outcome.succeeded:
            problems = outcome.rejected_files + outcome.failed_documents
            raise CommandError(f"Sample contract {spec.contract_number} was not ingested: {problems}")

        contract = outcome.succeeded[0]
        self.stdout.write(
            self.style.SUCCESS(
                f"Ingested {contract.contract_number} ({contract.carrier.carrier_code}): "
                f"{contract.freight_rates.count()} rates, "
                f"{contract.arbitrary_charges.count()} arbitrary charges."
            )
        )
