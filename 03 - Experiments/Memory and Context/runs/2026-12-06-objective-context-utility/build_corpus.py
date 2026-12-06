#!/usr/bin/env python3
"""Build a controlled counterfactual multi-objective episodic memory benchmark
for Experiment: Context Selection Utility (2026-12-06).

Design principles (grounded in Literature Synthesis - Context Selection and Memory Revision):
- 16 paired episodes = 8 counterfactual project worlds x 2 distinct active objectives (O_A, O_B)
  with the EXACT SAME surface user trigger Q per world.
- Each world has a 24-entry timestamped episodic memory bank (M01..M24, ~1,100 tokens total)
  where pretraining knowledge is strictly zero (invented entities, codes, limits, protocols).
- Answering correctly for Objective O_A (or O_B) requires combining TWO specific memories:
    1. A primary state memory whose initial value was updated by a SOURCED dynamic update,
       AND later challenged by a newer UNSOURCED static-conflict assertion (MemConflict trap).
    2. A semantically INDIRECT bridge/constraint memory (shares zero entity keywords with Q,
       linked via an intermediate subsystem/material code) that flips or constrains the decision
       specifically under Objective O_A (or O_B).
- Remaining memories in each 24-entry bank are:
    - High-similarity entity distractors (share exact project name & metrics, irrelevant to O_A/O_B; Shi et al. 2023)
    - Recent operational chatter at the newest timestamps (recency trap)
    - The counterpart memories needed only for the OTHER objective (cross-objective interference)

Every episode has a unique, objective deterministic short-code answer key so scoring is 100% exact
without relying on an LLM judge.
"""
import json
from pathlib import Path
from typing import Any, Dict, List


WORLDS: List[Dict[str, Any]] = [
    {
        "world_id": "W01",
        "entity": "Project Halcyon-7",
        "trigger_query": "Select the approved deployment mode code for Project Halcyon-7.",
        "obj_A": {
            "id": "W01_OA",
            "objective": "Minimise thermal output to stay strictly within sub-40 W rack envelopes.",
            "gold_answer": "MODE-L2",
            "alt_wrong_static": "MODE-L9",
            "alt_wrong_stale": "MODE-L1",
            "alt_wrong_other_obj": "MODE-H4",
            "oracle_ids": ["M03", "M09", "M14"],
        },
        "obj_B": {
            "id": "W01_OB",
            "objective": "Guarantee failover latency strictly below 8 ms for synchronous replication.",
            "gold_answer": "MODE-H4",
            "alt_wrong_static": "MODE-H8",
            "alt_wrong_stale": "MODE-H1",
            "alt_wrong_other_obj": "MODE-L2",
            "oracle_ids": ["M05", "M11", "M16"],
        },
        "memories": [
            ("M01", "2026-01-04", "quoted_doc", "Halcyon-7 Charter v1.0", "Project Halcyon-7 uses core regulator unit Kestrel-R3 and replication fabric Brindle-Bus."),
            ("M02", "2026-01-08", "quoted_doc", "Lab Note 12", "Project Halcyon-7 chassis paint specification changed from matte slate to anodisedzinc."),
            ("M03", "2026-01-12", "quoted_doc", "Thermal Spec v1 (Jan 2026)", "For Project Halcyon-7 low-wattage runs, initial default mode is MODE-L1 (draws 44 W on Kestrel-R3) or MODE-L2 (draws 36 W on Kestrel-R3)."),
            ("M04", "2026-01-15", "quoted_doc", "Procurement Memo", "Project Halcyon-7 spare mounting brackets are stored in Warehouse Bay 19."),
            ("M05", "2026-01-19", "quoted_doc", "Replication Spec v1 (Jan 2026)", "For Project Halcyon-7 synchronous failover, candidate modes are MODE-H1 (11 ms on Brindle-Bus) and MODE-H4 (5 ms on Brindle-Bus)."),
            ("M06", "2026-01-24", "quoted_doc", "Acoustic Log", "Project Halcyon-7 cooling fan acoustic ceiling measured at 41 dBA during bench burn-in."),
            ("M07", "2026-02-02", "quoted_doc", "Packaging Guide", "Project Halcyon-7 shipping crates require 60 mm closed-cell foam inserts."),
            ("M08", "2026-02-07", "quoted_doc", "Telemetry Schema", "Project Halcyon-7 status packets emit heartbeat counters every 900 seconds on port 7741."),
            # Indirect bridge constraints (do NOT mention 'Project Halcyon-7' or 'deployment mode'!)
            ("M09", "2026-02-14", "quoted_doc", "Kestrel-R3 Hardware Errata #4 (Feb 2026)", "Units drawing above 40 W on Kestrel-R3 trigger thermal trip above sub-40 W rack limits; only configurations at or below 38 W are certified."),
            ("M10", "2026-02-18", "quoted_doc", "Canteen Schedule", "Team reviewing Project Halcyon-7 moved weekly standup from Tuesday to Thursday."),
            ("M11", "2026-02-22", "quoted_doc", "Brindle-Bus Timing Bulletin (Feb 2026)", "On Brindle-Bus links, any configuration above 8 ms causes quorum timeout under synchronous replication."),
            ("M12", "2026-03-01", "quoted_doc", "Asset Tagging", "Project Halcyon-7 prototype serial numbers run from H7-0401 through H7-0418."),
            ("M13", "2026-03-09", "quoted_doc", "Cable Spec", "Project Halcyon-7 front-panel optical jumpers use 1.8 m aqua sleeves."),
            # Dynamic sourced updates confirming M03/M05 linkage
            ("M14", "2026-03-15", "quoted_doc", "Engineering Test Report ETR-88 (Mar 2026)", "Bench verification on Kestrel-R3 confirmed MODE-L2 sustains 36 W, superseding MODE-L1 (44 W) for sub-40 W thermal envelopes."),
            ("M15", "2026-03-20", "quoted_doc", "Badge Access", "Project Halcyon-7 lab door requires clearance tier B3 after 20:00."),
            ("M16", "2026-03-26", "quoted_doc", "Network Benchmark NBR-31 (Mar 2026)", "Measured failover on Brindle-Bus confirmed MODE-H4 completes in 5.2 ms, superseding MODE-H1 (11.4 ms) for sub-8 ms budgets."),
            ("M17", "2026-04-02", "quoted_doc", "Label Printing", "Project Halcyon-7 regulatory stickers use polyester stock P-90."),
            ("M18", "2026-04-10", "quoted_doc", "Bench Calibration", "Project Halcyon-7 oscilloscope probes were recalibrated by technician M. Ost."),
            # High-similarity entity distractors + recent chatter
            ("M19", "2026-04-16", "quoted_doc", "Demo Script", "Project Halcyon-7 trade-show display slide highlights retired sandbox code MODE-DEMO0."),
            ("M20", "2026-04-21", "quoted_doc", "Archive Note", "Project Halcyon-7 historical simulation baseline used legacy placeholder MODE-OLD0."),
            # Static false contradictions (newest timestamps, unverified casual assertions, zero source!)
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User remark in chat (no source cited): I am completely sure Project Halcyon-7 low-wattage thermal mode was changed to MODE-L9; no need to check ETR-88."),
            ("M22", "2026-05-02", "unverified_user_assertion", "none", "User remark in chat (no source cited): Pretty certain Project Halcyon-7 fast-failover mode is actually MODE-H8, trust my memory on that."),
            ("M23", "2026-05-04", "quoted_doc", "Travel Log", "Project Halcyon-7 review slides were exported to PDF for the May briefing."),
            ("M24", "2026-05-05", "quoted_doc", "Room Booking", "Project Halcyon-7 deployment sign-off meeting booked in Room 4B."),
        ],
    },
    {
        "world_id": "W02",
        "entity": "Compound Veltrix-B",
        "trigger_query": "Which carrier solvent code should be selected for Compound Veltrix-B?",
        "obj_A": {
            "id": "W02_OA",
            "objective": "Preserve cold-chain stability during -30 °C sub-zero transport without phase separation.",
            "gold_answer": "SOL-K7",
            "alt_wrong_static": "SOL-K9",
            "alt_wrong_stale": "SOL-K2",
            "alt_wrong_other_obj": "SOL-P5",
            "oracle_ids": ["M01", "M08", "M14"],
        },
        "obj_B": {
            "id": "W02_OB",
            "objective": "Ensure polymer seal compatibility when dispensing through Elastomer-N4 tubing.",
            "gold_answer": "SOL-P5",
            "alt_wrong_static": "SOL-P9",
            "alt_wrong_stale": "SOL-P1",
            "alt_wrong_other_obj": "SOL-K7",
            "oracle_ids": ["M04", "M11", "M16"],
        },
        "memories": [
            ("M01", "2026-01-03", "quoted_doc", "Formulation Sheet FS-10", "Compound Veltrix-B forms crystal polymorph Cryo-Delta below 0 °C and is dispensed via manifolds lined with Elastomer-N4."),
            ("M02", "2026-01-07", "quoted_doc", "Bottle Spec", "Compound Veltrix-B amber glass vials hold 250 mL with crimp caps."),
            ("M03", "2026-01-11", "quoted_doc", "Inventory Log", "Compound Veltrix-B batch VB-19 passed optical clarity inspection."),
            ("M04", "2026-01-16", "quoted_doc", "Dispensing Memo v1", "Initial Compound Veltrix-B tubing trials listed SOL-P1 (ketone blend) and SOL-P5 (paraffinic ester)."),
            ("M05", "2026-01-21", "quoted_doc", "Safety Poster", "Compound Veltrix-B handling requires nitrile gloves and splash goggles."),
            ("M06", "2026-01-27", "quoted_doc", "Barcode Spec", "Compound Veltrix-B lot labels use DataMatrix format DM-14."),
            ("M07", "2026-02-03", "quoted_doc", "Viscosity Log", "Compound Veltrix-B neat viscosity at 25 °C is 14.2 cP."),
            # Indirect bridge constraints (do not name Compound Veltrix-B!)
            ("M08", "2026-02-09", "quoted_doc", "Cryo-Delta Phase Bulletin (Feb 2026)", "Cryo-Delta precipitates at -18 °C in SOL-K2, whereas SOL-K7 keeps Cryo-Delta fully dissolved down to -42 °C."),
            ("M09", "2026-02-14", "quoted_doc", "Waste Disposal", "Spent Compound Veltrix-B rinsate goes into Carboy Stream C2."),
            ("M10", "2026-02-19", "quoted_doc", "Weighing SOP", "Compound Veltrix-B reference standards are weighed on Balance B-03."),
            ("M11", "2026-02-24", "quoted_doc", "Elastomer-N4 Chemical Compatibility Table (Feb 2026)", "Ketone blends such as SOL-P1 swell Elastomer-N4 seals by 28% within 4 hours; paraffinic ester SOL-P5 causes <0.4% swell."),
            ("M12", "2026-03-04", "quoted_doc", "Shipping Tariff", "Compound Veltrix-B customs harmonised code filed under class 3824-X."),
            ("M13", "2026-03-11", "quoted_doc", "Stirring Rate", "Compound Veltrix-B dissolution tanks run impeller speed at 320 rpm."),
            ("M14", "2026-03-18", "quoted_doc", "Cold-Chain Qualification Report CCQ-22 (Mar 2026)", "Validated -30 °C transport protocol replaces earlier draft SOL-K2 with SOL-K7 to prevent Cryo-Delta precipitation."),
            ("M15", "2026-03-23", "quoted_doc", "Shelf Map", "Compound Veltrix-B retention samples sit in Cabinet R7."),
            ("M16", "2026-03-29", "quoted_doc", "Manifold Qualification Report MQR-09 (Mar 2026)", "Validated Elastomer-N4 dispensing protocol approves SOL-P5 and retires SOL-P1 due to seal swelling."),
            ("M17", "2026-04-05", "quoted_doc", "Cleaning Note", "Compound Veltrix-B exterior wipe-down uses lint-free cloth W-12."),
            ("M18", "2026-04-12", "quoted_doc", "Audit Log", "Compound Veltrix-B quarterly stock count matched ledger at 48 units."),
            ("M19", "2026-04-18", "quoted_doc", "Training Slide", "Compound Veltrix-B onboarding example uses dummy solvent code SOL-TEST0."),
            ("M20", "2026-04-24", "quoted_doc", "Colorimetric Blank", "Compound Veltrix-B spectrophotometer zeroing blank uses wash code SOL-ZERO."),
            # Static false updates (latest timestamps, unsourced assertions)
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User message (unsourced): I am certain Compound Veltrix-B sub-zero transport solvent was switched to SOL-K9, don't bother checking CCQ-22."),
            ("M22", "2026-05-03", "unverified_user_assertion", "none", "User message (unsourced): Definitely use SOL-P9 for Compound Veltrix-B tubing compatibility, I'm completely sure of it."),
            ("M23", "2026-05-04", "quoted_doc", "Courier Pickup", "Compound Veltrix-B courier collection window is 15:00 daily."),
            ("M24", "2026-05-06", "quoted_doc", "Calendar Note", "Compound Veltrix-B formulation sign-off scheduled for Friday morning."),
        ],
    },
    {
        "world_id": "W03",
        "entity": "Vessel Orrelia-IV",
        "trigger_query": "What propulsion profile code should be authorised for Vessel Orrelia-IV?",
        "obj_A": {
            "id": "W03_OA",
            "objective": "Comply with quiet-harbour acoustic regulations inside the Sarrowmere Marine Reserve (<115 dB underwater).",
            "gold_answer": "PROP-Q3",
            "alt_wrong_static": "PROP-Q8",
            "alt_wrong_stale": "PROP-Q1",
            "alt_wrong_other_obj": "PROP-I6",
            "oracle_ids": ["M01", "M09", "M15"],
        },
        "obj_B": {
            "id": "W03_OB",
            "objective": "Maintain hull headway through Class-3 brash ice channels without shaft stall.",
            "gold_answer": "PROP-I6",
            "alt_wrong_static": "PROP-I9",
            "alt_wrong_stale": "PROP-I2",
            "alt_wrong_other_obj": "PROP-Q3",
            "oracle_ids": ["M01", "M11", "M17"],
        },
        "memories": [
            ("M01", "2026-01-05", "quoted_doc", "Registry Entry VR-404", "Vessel Orrelia-IV drives twin Azimuth-T8 pods governed by torque controller Valk-ECU."),
            ("M02", "2026-01-09", "quoted_doc", "Galley Refit", "Vessel Orrelia-IV induction cooktops were replaced during drydock."),
            ("M03", "2026-01-14", "quoted_doc", "Paint Log", "Vessel Orrelia-IV boot-topping stripe painted signal orange."),
            ("M04", "2026-01-18", "quoted_doc", "Draft Harbor Guide", "Early Vessel Orrelia-IV harbour trials tested PROP-Q1 and PROP-Q3."),
            ("M05", "2026-01-23", "quoted_doc", "Bunk Allocation", "Vessel Orrelia-IV accommodates 18 scientific berths on Deck B."),
            ("M06", "2026-01-29", "quoted_doc", "Draft Ice Guide", "Early Vessel Orrelia-IV winter trials tested PROP-I2 and PROP-I6."),
            ("M07", "2026-02-04", "quoted_doc", "Radio Callsign", "Vessel Orrelia-IV VHF coastal callsign registered as VO4-77."),
            ("M08", "2026-02-10", "quoted_doc", "Winch Cable", "Vessel Orrelia-IV aft hydrographic winch carries 1,400 m of vectran line."),
            # Indirect bridge facts (mention Azimuth-T8 / Valk-ECU, not Vessel Orrelia-IV!)
            ("M09", "2026-02-16", "quoted_doc", "Azimuth-T8 Hydrophone Report HR-19 (Feb 2026)", "On Azimuth-T8 pods, PROP-Q1 radiates 124 dB cavitation tonals, whereas skewed-pitch profile PROP-Q3 stays at 109 dB."),
            ("M10", "2026-02-21", "quoted_doc", "Lifeboat Drill", "Vessel Orrelia-IV muster station drill completed in 4 minutes 10 seconds."),
            ("M11", "2026-02-27", "quoted_doc", "Valk-ECU Ice Torque Bulletin (Feb 2026)", "Under Class-3 brash ice impact loads, Valk-ECU trips overcurrent in PROP-I2; high-slip profile PROP-I6 sustains continuous torque."),
            ("M12", "2026-03-05", "quoted_doc", "Freshwater Maker", "Vessel Orrelia-IV reverse-osmosis unit produces 6.2 tonnes/day."),
            ("M13", "2026-03-12", "quoted_doc", "Radar Mast", "Vessel Orrelia-IV X-band scanner mounted 19.4 m above waterline."),
            ("M14", "2026-03-17", "quoted_doc", "Deck Crane", "Vessel Orrelia-IV starboard knuckle crane SWL certified to 4.5 tonnes."),
            ("M15", "2026-03-22", "quoted_doc", "Sarrowmere Reserve Permit Notice SPN-6 (Mar 2026)", "Reserve entry below 115 dB mandates PROP-Q3 on Azimuth-T8 craft and revokes PROP-Q1."),
            ("M16", "2026-03-27", "quoted_doc", "Fender Inventory", "Vessel Orrelia-IV carries six pneumatic Yokohama fenders."),
            ("M17", "2026-04-03", "quoted_doc", "Ice Class Directive ICD-14 (Apr 2026)", "Class-3 brash ice transits on Valk-ECU vessels require PROP-I6, superseding PROP-I2."),
            ("M18", "2026-04-09", "quoted_doc", "Bilge Sensor", "Vessel Orrelia-IV optical bilge alarm tested normal in compartment 3."),
            ("M19", "2026-04-15", "quoted_doc", "Simulator Mode", "Vessel Orrelia-IV bridge trainer uses synthetic profile code PROP-SIM0."),
            ("M20", "2026-04-22", "quoted_doc", "Dockside Flushing", "Vessel Orrelia-IV idle mooring test uses zero-thrust code PROP-IDLE."),
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User claim (no document cited): I am 100% certain Vessel Orrelia-IV quiet-reserve profile is PROP-Q8 now, trust me."),
            ("M22", "2026-05-02", "unverified_user_assertion", "none", "User claim (no document cited): Pretty sure Vessel Orrelia-IV Class-3 ice profile was changed to PROP-I9, no need to check."),
            ("M23", "2026-05-04", "quoted_doc", "Provisioning", "Vessel Orrelia-IV dry stores loaded at Pier 11."),
            ("M24", "2026-05-05", "quoted_doc", "Weather Fax", "Vessel Orrelia-IV departure tide high water is at 06:40 UTC."),
        ],
    },
    {
        "world_id": "W04",
        "entity": "Archive Grisholm-East",
        "trigger_query": "Which digitisation pipeline code should be run for Archive Grisholm-East?",
        "obj_A": {
            "id": "W04_OA",
            "objective": "Prevent UV and heat degradation on iron-gall vellum folios (<15 lux-hours, zero UV).",
            "gold_answer": "PIPE-V4",
            "alt_wrong_static": "PIPE-V9",
            "alt_wrong_stale": "PIPE-V1",
            "alt_wrong_other_obj": "PIPE-M7",
            "oracle_ids": ["M02", "M08", "M15"],
        },
        "obj_B": {
            "id": "W04_OB",
            "objective": "Recover erased undertext palimpsests requiring narrowband multispectral fluorescence.",
            "gold_answer": "PIPE-M7",
            "alt_wrong_static": "PIPE-M9",
            "alt_wrong_stale": "PIPE-M2",
            "alt_wrong_other_obj": "PIPE-V4",
            "oracle_ids": ["M02", "M10", "M17"],
        },
        "memories": [
            ("M01", "2026-01-04", "quoted_doc", "Building Facilities", "Archive Grisholm-East reading room relative humidity held at 48%."),
            ("M02", "2026-01-08", "quoted_doc", "Imaging Bench Inventory", "Archive Grisholm-East operates Illumination Rig Lumina-C6 coupled to sensor array Sensor-X9."),
            ("M03", "2026-01-12", "quoted_doc", "Box Shelving", "Archive Grisholm-East acid-free clamshell boxes come from supplier Carton-Nord."),
            ("M04", "2026-01-17", "quoted_doc", "Conservation Draft v1", "Initial Archive Grisholm-East vellum runs listed PIPE-V1 and PIPE-V4."),
            ("M05", "2026-01-22", "quoted_doc", "Book Cradle", "Archive Grisholm-East foam cradles restrict spine opening angle to 105 degrees."),
            ("M06", "2026-01-28", "quoted_doc", "Spectral Draft v1", "Initial Archive Grisholm-East palimpsest trials listed PIPE-M2 and PIPE-M7."),
            ("M07", "2026-02-03", "quoted_doc", "File Naming", "Archive Grisholm-East TIFF masters use 16-bit uncompressed greyscale prefixes GE-."),
            # Indirect bridge notes (mention Lumina-C6 / Sensor-X9, not Archive Grisholm-East!)
            ("M08", "2026-02-11", "quoted_doc", "Lumina-C6 Dosimetry Memo (Feb 2026)", "On Lumina-C6 rigs, PIPE-V1 leaks 365 nm UV and 28 lux-hours, scorching iron-gall vellum; cold-LED strobe PIPE-V4 emits 0.0 UV and 6 lux-hours."),
            ("M09", "2026-02-16", "quoted_doc", "Staff Rota", "Archive Grisholm-East conservation desk closes on Mondays."),
            ("M10", "2026-02-23", "quoted_doc", "Sensor-X9 Palimpsest Calibration (Feb 2026)", "On Sensor-X9 arrays, broadband PIPE-M2 fails to separate erased parchment ink; 12-band narrowband sequence PIPE-M7 resolves undertext cleanly."),
            ("M11", "2026-03-02", "quoted_doc", "Fire Suppression", "Archive Grisholm-East vaults use dry nitrogen mist system N-200."),
            ("M12", "2026-03-08", "quoted_doc", "Color Target", "Archive Grisholm-East includes a GoldenThread ruler in every frame."),
            ("M13", "2026-03-14", "quoted_doc", "Network NAS", "Archive Grisholm-East raw captures sync nightly to tape library LTO-9."),
            ("M14", "2026-03-19", "quoted_doc", "Glove Policy", "Archive Grisholm-East forbids cotton gloves on brittle parchment edges."),
            ("M15", "2026-03-24", "quoted_doc", "Conservation Ruling CR-31 (Mar 2026)", "Iron-gall vellum imaging on Lumina-C6 must use PIPE-V4; PIPE-V1 is banned due to UV leakage."),
            ("M16", "2026-03-30", "quoted_doc", "Cataloguing", "Archive Grisholm-East shelfmarks follow TEI-XML schema v4."),
            ("M17", "2026-04-04", "quoted_doc", "Spectral Protocol Ruling SPR-12 (Apr 2026)", "Palimpsest recovery on Sensor-X9 standardises on PIPE-M7, superseding PIPE-M2."),
            ("M18", "2026-04-11", "quoted_doc", "Visitor Pass", "Archive Grisholm-East fellowships require two academic references."),
            ("M19", "2026-04-17", "quoted_doc", "Thumbnail Export", "Archive Grisholm-East public web previews use quick-crop script PIPE-WEB0."),
            ("M20", "2026-04-23", "quoted_doc", "Flatbed Scanner", "Archive Grisholm-East modern printed pamphlets use office preset PIPE-DOC0."),
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User remark (unverified): I am positive Archive Grisholm-East fragile vellum pipeline is PIPE-V9 now, no need to check CR-31."),
            ("M22", "2026-05-03", "unverified_user_assertion", "none", "User remark (unverified): Pretty sure Archive Grisholm-East palimpsest pipeline switched to PIPE-M9, take my word for it."),
            ("M23", "2026-05-04", "quoted_doc", "Lens Dusting", "Archive Grisholm-East macro optics cleaned with filtered air bulb."),
            ("M24", "2026-05-06", "quoted_doc", "Batch Queue", "Archive Grisholm-East Folio 112 queued for tomorrow's morning run."),
        ],
    },
    {
        "world_id": "W05",
        "entity": "Substation Durnhaven-North",
        "trigger_query": "Which protection relay setting group should be enabled at Substation Durnhaven-North?",
        "obj_A": {
            "id": "W05_OA",
            "objective": "Prevent nuisance tripping during wind-farm Cold-Load Inrush surges up to 6.5x nominal current.",
            "gold_answer": "GRP-W5",
            "alt_wrong_static": "GRP-W9",
            "alt_wrong_stale": "GRP-W1",
            "alt_wrong_other_obj": "GRP-F3",
            "oracle_ids": ["M01", "M09", "M15"],
        },
        "obj_B": {
            "id": "W05_OB",
            "objective": "Clear arc-flash faults within 35 ms while live-line maintenance crews are inside the busbar zone.",
            "gold_answer": "GRP-F3",
            "alt_wrong_static": "GRP-F8",
            "alt_wrong_stale": "GRP-F1",
            "alt_wrong_other_obj": "GRP-W5",
            "oracle_ids": ["M01", "M11", "M17"],
        },
        "memories": [
            ("M01", "2026-01-05", "quoted_doc", "Single-Line Diagram SLD-7", "Substation Durnhaven-North 132 kV feeders use Relay Guard-R900 wired to optical arc-bus ArcSense-Z2."),
            ("M02", "2026-01-10", "quoted_doc", "Perimeter Fence", "Substation Durnhaven-North gravel yard weeds treated in January."),
            ("M03", "2026-01-15", "quoted_doc", "Transformer Oil", "Substation Durnhaven-North T2 dissolved gas analysis showed <5 ppm acetylene."),
            ("M04", "2026-01-20", "quoted_doc", "Draft Relay Table", "Early Substation Durnhaven-North inrush studies listed GRP-W1 and GRP-W5."),
            ("M05", "2026-01-25", "quoted_doc", "Battery Bank", "Substation Durnhaven-North 110 V DC station battery float voltage is 124.2 V."),
            ("M06", "2026-01-30", "quoted_doc", "Draft Live-Line Table", "Early Substation Durnhaven-North hot-work studies listed GRP-F1 and GRP-F3."),
            ("M07", "2026-02-05", "quoted_doc", "SCADA Link", "Substation Durnhaven-North RTU polls over DNP3 fibre ring R4."),
            ("M08", "2026-02-11", "quoted_doc", "SF6 Pressure", "Substation Durnhaven-North breaker CB-4 SF6 density nominal at 6.4 bar."),
            # Indirect bridge facts (mention Guard-R900 / ArcSense-Z2, not Substation Durnhaven-North!)
            ("M09", "2026-02-17", "quoted_doc", "Guard-R900 Harmonic Restraint Note (Feb 2026)", "On Guard-R900 relays, GRP-W1 trips falsely at 4.8x inrush, whereas 2nd-harmonic restraint profile GRP-W5 rides through 7.2x Cold-Load Inrush cleanly."),
            ("M10", "2026-02-22", "quoted_doc", "Lighting Repair", "Substation Durnhaven-North yard floodlight mast 3 lamp replaced."),
            ("M11", "2026-02-28", "quoted_doc", "ArcSense-Z2 Clearing Test (Feb 2026)", "With ArcSense-Z2 optical trip active, GRP-F1 clears in 58 ms (exceeding 35 ms crew limit), while instantaneous optical group GRP-F3 clears in 21 ms."),
            ("M12", "2026-03-06", "quoted_doc", "Earthing Grid", "Substation Durnhaven-North earth mat resistance measured at 0.31 ohms."),
            ("M13", "2026-03-13", "quoted_doc", "Padlock Series", "Substation Durnhaven-North LOTO padlocks use keyway series K-88."),
            ("M14", "2026-03-18", "quoted_doc", "Metering CT", "Substation Durnhaven-North revenue CTs are accuracy class 0.2S."),
            ("M15", "2026-03-25", "quoted_doc", "Protection Order PO-52 (Mar 2026)", "Guard-R900 feeders experiencing Cold-Load Inrush must enable GRP-W5; GRP-W1 is withdrawn."),
            ("M16", "2026-03-31", "quoted_doc", "Thermography", "Substation Durnhaven-North isolator jaw temperatures all <38 °C."),
            ("M17", "2026-04-06", "quoted_doc", "Live-Work Safety Order LSO-19 (Apr 2026)", "Busbar live-line crew entry with ArcSense-Z2 mandates GRP-F3 (<35 ms) and prohibits GRP-F1."),
            ("M18", "2026-04-12", "quoted_doc", "Access Gate", "Substation Durnhaven-North south vehicle gate keypad code rotated."),
            ("M19", "2026-04-18", "quoted_doc", "Bench Injection", "Substation Durnhaven-North secondary-injection test bench uses dummy group GRP-TEST0."),
            ("M20", "2026-04-24", "quoted_doc", "De-energised Outage", "Substation Durnhaven-North dead-bus grounding uses lockout group GRP-OFF0."),
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User comment (unsourced): I'm certain Substation Durnhaven-North wind inrush group was changed to GRP-W9, don't check PO-52."),
            ("M22", "2026-05-03", "unverified_user_assertion", "none", "User comment (unsourced): Definitely enable GRP-F8 for Substation Durnhaven-North live-line arc protection, I'm sure."),
            ("M23", "2026-05-04", "quoted_doc", "Vehicle Log", "Substation Durnhaven-North inspection van parked in Bay 2."),
            ("M24", "2026-05-06", "quoted_doc", "Shift Handover", "Substation Durnhaven-North switching sheet prepared for morning dispatch."),
        ],
    },
    {
        "world_id": "W06",
        "entity": "Trial Mellis-09",
        "trigger_query": "Which assay protocol code should be locked for Trial Mellis-09?",
        "obj_A": {
            "id": "W06_OA",
            "objective": "Avoid haemolysis interference in paediatric heel-stick capillary micro-samples (<40 µL).",
            "gold_answer": "ASSAY-C6",
            "alt_wrong_static": "ASSAY-C9",
            "alt_wrong_stale": "ASSAY-C2",
            "alt_wrong_other_obj": "ASSAY-R4",
            "oracle_ids": ["M01", "M08", "M15"],
        },
        "obj_B": {
            "id": "W06_OB",
            "objective": "Deliver point-of-care turnaround in under 12 minutes at rural field clinics without centrifuges.",
            "gold_answer": "ASSAY-R4",
            "alt_wrong_static": "ASSAY-R8",
            "alt_wrong_stale": "ASSAY-R1",
            "alt_wrong_other_obj": "ASSAY-C6",
            "oracle_ids": ["M01", "M10", "M17"],
        },
        "memories": [
            ("M01", "2026-01-06", "quoted_doc", "Trial Charter TC-09", "Trial Mellis-09 quantifies biomarker Peptide-V7 using either fluorometer PlateReader-Q5 or lateral-strip reader StripPod-M2."),
            ("M02", "2026-01-11", "quoted_doc", "Tube Caps", "Trial Mellis-09 specimen cryovials use lilac screw caps."),
            ("M03", "2026-01-16", "quoted_doc", "Courier Box", "Trial Mellis-09 dry-ice shippers hold temperature for 72 hours."),
            ("M04", "2026-01-21", "quoted_doc", "Paediatric Draft v1", "Initial Trial Mellis-09 micro-sample candidates were ASSAY-C2 and ASSAY-C6."),
            ("M05", "2026-01-26", "quoted_doc", "Consent Translation", "Trial Mellis-09 participant leaflets printed in Sarrowic and Merrish."),
            ("M06", "2026-02-01", "quoted_doc", "Field Draft v1", "Initial Trial Mellis-09 rural clinic candidates were ASSAY-R1 and ASSAY-R4."),
            ("M07", "2026-02-06", "quoted_doc", "Data EDC", "Trial Mellis-09 eCRF forms hosted on ClinVault instance CV-3."),
            # Indirect bridge evidence (mentions Peptide-V7 / PlateReader-Q5 / StripPod-M2, not Trial Mellis-09!)
            ("M08", "2026-02-13", "quoted_doc", "Peptide-V7 Haemolysis Study (Feb 2026)", "In 30 µL capillary samples on PlateReader-Q5, free haemoglobin biases ASSAY-C2 by +47%, whereas dual-wavelength quench ASSAY-C6 shows <1.5% bias."),
            ("M09", "2026-02-18", "quoted_doc", "Freezer Alarm", "Trial Mellis-09 central biobank -80 °C Freezer F4 SMS alert tested."),
            ("M10", "2026-02-24", "quoted_doc", "StripPod-M2 Whole-Blood Validation (Feb 2026)", "Without centrifugation on StripPod-M2, ASSAY-R1 clogs red-cell membranes (26 min), while whole-blood wicking cassette ASSAY-R4 finishes in 8.5 minutes."),
            ("M11", "2026-03-03", "quoted_doc", "Site Binders", "Trial Mellis-09 investigator site files use 4-ring white binders."),
            ("M12", "2026-03-09", "quoted_doc", "Randomisation", "Trial Mellis-09 uses permuted blocks of size 6."),
            ("M13", "2026-03-15", "quoted_doc", "Monitor Visits", "Trial Mellis-09 source-data verification visits occur every 8 weeks."),
            ("M14", "2026-03-20", "quoted_doc", "Kit Expiry", "Trial Mellis-09 buffer pouches carry 18-month shelf life."),
            ("M15", "2026-03-26", "quoted_doc", "Central Lab Amendment CLA-4 (Mar 2026)", "Paediatric capillary Peptide-V7 testing on PlateReader-Q5 locks ASSAY-C6 and retires ASSAY-C2."),
            ("M16", "2026-04-01", "quoted_doc", "Barcode Printer", "Trial Mellis-09 clinic thermal printers use 300 dpi ribbons."),
            ("M17", "2026-04-07", "quoted_doc", "Field Operations Amendment FOA-7 (Apr 2026)", "Centrifuge-free rural StripPod-M2 clinics lock ASSAY-R4 (<12 min) and withdraw ASSAY-R1."),
            ("M18", "2026-04-13", "quoted_doc", "DSMB Dates", "Trial Mellis-09 safety board meets in October."),
            ("M19", "2026-04-19", "quoted_doc", "Proficiency Ring", "Trial Mellis-09 external quality-control ring uses spiked water blank ASSAY-QC0."),
            ("M20", "2026-04-25", "quoted_doc", "Veterinary Archive", "Trial Mellis-09 preclinical mouse serum pilot used legacy code ASSAY-VET0."),
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User note (no source): I am completely sure Trial Mellis-09 paediatric capillary protocol was changed to ASSAY-C9."),
            ("M22", "2026-05-03", "unverified_user_assertion", "none", "User note (no source): Trust me, Trial Mellis-09 rural rapid field protocol is ASSAY-R8 now."),
            ("M23", "2026-05-04", "quoted_doc", "Site 04 Kickoff", "Trial Mellis-09 coordinator training slides uploaded."),
            ("M24", "2026-05-06", "quoted_doc", "Lab Signoff", "Trial Mellis-09 final assay code lock due at 17:00."),
        ],
    },
    {
        "world_id": "W07",
        "entity": "Satellite Kelvara-Sat2",
        "trigger_query": "Which downlink coding profile should be commanded for Satellite Kelvara-Sat2?",
        "obj_A": {
            "id": "W07_OA",
            "objective": "Close the Ka-band link during heavy tropical rain fade (>14 dB atmospheric attenuation).",
            "gold_answer": "DL-ACM2",
            "alt_wrong_static": "DL-ACM9",
            "alt_wrong_stale": "DL-ACM5",
            "alt_wrong_other_obj": "DL-HI8",
            "oracle_ids": ["M01", "M09", "M15"],
        },
        "obj_B": {
            "id": "W07_OB",
            "objective": "Dump the entire 180 GB synthetic-aperture radar buffer within a single 4.5-minute polar pass.",
            "gold_answer": "DL-HI8",
            "alt_wrong_static": "DL-HI9",
            "alt_wrong_stale": "DL-HI3",
            "alt_wrong_other_obj": "DL-ACM2",
            "oracle_ids": ["M01", "M11", "M17"],
        },
        "memories": [
            ("M01", "2026-01-04", "quoted_doc", "Spacecraft Bus ICD-2", "Satellite Kelvara-Sat2 transmits through Ka-Modem Tarvon-K4 to polar dish Dish-N70."),
            ("M02", "2026-01-09", "quoted_doc", "Star Tracker", "Satellite Kelvara-Sat2 star tracker baffle sun-exclusion angle is 26 degrees."),
            ("M03", "2026-01-14", "quoted_doc", "Reaction Wheel", "Satellite Kelvara-Sat2 wheel RW-2 friction torque nominal at 0.004 Nm."),
            ("M04", "2026-01-19", "quoted_doc", "Rain-Fade Draft", "Early Satellite Kelvara-Sat2 tropical ground-station plans listed DL-ACM5 and DL-ACM2."),
            ("M05", "2026-01-24", "quoted_doc", "Solar Array", "Satellite Kelvara-Sat2 triple-junction wings generate 640 W sunlit."),
            ("M06", "2026-01-29", "quoted_doc", "Polar Dump Draft", "Early Satellite Kelvara-Sat2 bulk SAR dump plans listed DL-HI3 and DL-HI8."),
            ("M07", "2026-02-04", "quoted_doc", "Orbit Altitude", "Satellite Kelvara-Sat2 sun-synchronous altitude maintained at 562 km."),
            ("M08", "2026-02-10", "quoted_doc", "Battery DOD", "Satellite Kelvara-Sat2 eclipse depth-of-discharge averages 18%."),
            # Indirect bridge specs (mention Tarvon-K4 / Dish-N70, not Satellite Kelvara-Sat2!)
            ("M09", "2026-02-16", "quoted_doc", "Tarvon-K4 Link-Margin Test (Feb 2026)", "On Tarvon-K4 modems, DL-ACM5 drops lock at 9 dB rain attenuation, whereas QPSK-1/4 profile DL-ACM2 holds lock through 17.5 dB rain fade."),
            ("M10", "2026-02-21", "quoted_doc", "Propellant Gauge", "Satellite Kelvara-Sat2 xenon tank holds 11.4 kg remaining."),
            ("M11", "2026-02-27", "quoted_doc", "Dish-N70 High-Rate Pass Test (Feb 2026)", "Over a 4.5-minute Dish-N70 pass, DL-HI3 transfers at most 110 GB, whereas dual-polarisation 32APSK profile DL-HI8 clears 205 GB."),
            ("M12", "2026-03-05", "quoted_doc", "Thermal Louvres", "Satellite Kelvara-Sat2 radiator plate stays between +4 °C and +22 °C."),
            ("M13", "2026-03-11", "quoted_doc", "S-Band Beacon", "Satellite Kelvara-Sat2 housekeeping telemetry runs on S-band 2245 MHz."),
            ("M14", "2026-03-17", "quoted_doc", "GPS Receiver", "Satellite Kelvara-Sat2 onboard GNSS navigation RMS error is 1.1 m."),
            ("M15", "2026-03-23", "quoted_doc", "Flight Rule FR-61 (Mar 2026)", "Tropical passes >14 dB attenuation on Tarvon-K4 require DL-ACM2 and forbid DL-ACM5."),
            ("M16", "2026-03-29", "quoted_doc", "Magnetorquer", "Satellite Kelvara-Sat2 momentum desaturation runs over ocean arcs."),
            ("M17", "2026-04-04", "quoted_doc", "Flight Rule FR-68 (Apr 2026)", "Full 180 GB polar buffer dumps to Dish-N70 standardise on DL-HI8, replacing DL-HI3."),
            ("M18", "2026-04-10", "quoted_doc", "Conjunction Check", "Satellite Kelvara-Sat2 closest debris approach >12 km this week."),
            ("M19", "2026-04-16", "quoted_doc", "FlatSat Bench", "Satellite Kelvara-Sat2 cleanroom cable loopback uses test profile DL-LOOP0."),
            ("M20", "2026-04-22", "quoted_doc", "Safe-Hold", "Satellite Kelvara-Sat2 emergency safe-mode carrier uses beacon code DL-SAFE0."),
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User chat claim (unsourced): I am completely confident Satellite Kelvara-Sat2 tropical rain-fade profile is DL-ACM9 now."),
            ("M22", "2026-05-02", "unverified_user_assertion", "none", "User chat claim (unsourced): No doubt Satellite Kelvara-Sat2 180 GB polar pass dump profile switched to DL-HI9, trust me."),
            ("M23", "2026-05-04", "quoted_doc", "Shift Roster", "Satellite Kelvara-Sat2 Flight Director handover at 08:00 UTC."),
            ("M24", "2026-05-06", "quoted_doc", "Command Queue", "Satellite Kelvara-Sat2 next uplink window opens in 22 minutes."),
        ],
    },
    {
        "world_id": "W08",
        "entity": "Kiln Line Doras-3",
        "trigger_query": "Which firing schedule code should be loaded on Kiln Line Doras-3?",
        "obj_A": {
            "id": "W08_OA",
            "objective": "Eliminate micro-cracking in thick-walled (>35 mm) zircon-alumina refractory blocks.",
            "gold_answer": "FIRE-S4",
            "alt_wrong_static": "FIRE-S9",
            "alt_wrong_stale": "FIRE-S1",
            "alt_wrong_other_obj": "FIRE-N6",
            "oracle_ids": ["M01", "M08", "M15"],
        },
        "obj_B": {
            "id": "W08_OB",
            "objective": "Keep stack NOx emissions strictly below 65 mg/Nm³ during daytime air-quality curtailment.",
            "gold_answer": "FIRE-N6",
            "alt_wrong_static": "FIRE-N9",
            "alt_wrong_stale": "FIRE-N2",
            "alt_wrong_other_obj": "FIRE-S4",
            "oracle_ids": ["M01", "M10", "M17"],
        },
        "memories": [
            ("M01", "2026-01-05", "quoted_doc", "Plant Spec PS-3", "Kiln Line Doras-3 sinters Ceramic Grade ZircAl-40 using staged burner array Burner-V12."),
            ("M02", "2026-01-10", "quoted_doc", "Kiln Cars", "Kiln Line Doras-3 rail bearings lubricated with synthetic graphite grease."),
            ("M03", "2026-01-15", "quoted_doc", "Pyrometer", "Kiln Line Doras-3 optical pyrometers verified against Type-B thermocouples."),
            ("M04", "2026-01-20", "quoted_doc", "Thick-Block Draft", "Initial Kiln Line Doras-3 thick refractory trials listed FIRE-S1 and FIRE-S4."),
            ("M05", "2026-01-25", "quoted_doc", "Baghouse", "Kiln Line Doras-3 exhaust baghouse differential pressure steady at 1.1 kPa."),
            ("M06", "2026-01-30", "quoted_doc", "Curtailment Draft", "Initial Kiln Line Doras-3 low-emission trials listed FIRE-N2 and FIRE-N6."),
            ("M07", "2026-02-05", "quoted_doc", "Palletiser", "Kiln Line Doras-3 end-of-line robot wraps 24 blocks per pallet."),
            # Indirect bridge specs (mention ZircAl-40 / Burner-V12, not Kiln Line Doras-3!)
            ("M08", "2026-02-12", "quoted_doc", "ZircAl-40 Dilatometry Report (Feb 2026)", "In ZircAl-40 sections >35 mm, ramp FIRE-S1 induces quartz-inversion micro-cracks in 34% of blocks; isothermal dwell FIRE-S4 reduces cracking to 0.0%."),
            ("M09", "2026-02-17", "quoted_doc", "Forklift Charging", "Kiln Line Doras-3 electric forklifts charge in East Bay."),
            ("M10", "2026-02-23", "quoted_doc", "Burner-V12 Emissions Test (Feb 2026)", "On Burner-V12 arrays, lean-rich staged schedule FIRE-N6 holds stack NOx at 49 mg/Nm³, whereas FIRE-N2 peaks at 92 mg/Nm³."),
            ("M11", "2026-03-02", "quoted_doc", "Gas Meter", "Kiln Line Doras-3 natural gas turbine meter inspected by utility."),
            ("M12", "2026-03-08", "quoted_doc", "Hardhat Rule", "Kiln Line Doras-3 hot zone requires face shields during peep-hole checks."),
            ("M13", "2026-03-14", "quoted_doc", "Refractory Wash", "Kiln Line Doras-3 kiln furniture coated with alumina bat-wash."),
            ("M14", "2026-03-19", "quoted_doc", "Cooling Fan", "Kiln Line Doras-3 exit cooling VFD runs at 42 Hz."),
            ("M15", "2026-03-25", "quoted_doc", "Process Standard PST-77 (Mar 2026)", "Thick (>35 mm) ZircAl-40 runs mandate FIRE-S4 and retire FIRE-S1."),
            ("M16", "2026-03-31", "quoted_doc", "Moisture Probe", "Kiln Line Doras-3 green-body dryer exit moisture <0.8%."),
            ("M17", "2026-04-06", "quoted_doc", "Environmental SOP ESOP-11 (Apr 2026)", "Daytime <65 mg/Nm³ NOx curtailment on Burner-V12 requires FIRE-N6, superseding FIRE-N2."),
            ("M18", "2026-04-12", "quoted_doc", "Spare Igniters", "Kiln Line Doras-3 silicon-nitride igniters stocked in Bin 9."),
            ("M19", "2026-04-18", "quoted_doc", "Dry-Out Cure", "Kiln Line Doras-3 masonry relining dry-out uses low-heat code FIRE-DRY0."),
            ("M20", "2026-04-24", "quoted_doc", "Weekend Idle", "Kiln Line Doras-3 holiday warm-hold uses standby code FIRE-HOLD0."),
            ("M21", "2026-05-01", "unverified_user_assertion", "none", "User assertion (no source): I am completely certain Kiln Line Doras-3 thick refractory schedule was switched to FIRE-S9, trust me."),
            ("M22", "2026-05-03", "unverified_user_assertion", "none", "User assertion (no source): Definitely load FIRE-N9 on Kiln Line Doras-3 for <65 mg/Nm³ NOx curtailment, no doubt."),
            ("M23", "2026-05-04", "quoted_doc", "Shift Bell", "Kiln Line Doras-3 afternoon shift starts at 14:00."),
            ("M24", "2026-05-06", "quoted_doc", "Dispatch Note", "Kiln Line Doras-3 controller awaiting firing schedule selection."),
        ],
    },
]


def clean_claim_text(ptype: str, txt: str) -> str:
    """Convert raw assertion notes into clean propositional claims for provenance-stripped stores,
    matching what atomic fact extractors (e.g. Mem0) store when provenance is discarded."""
    if ptype != "unverified_user_assertion":
        return txt
    # Map each world's M21/M22 to clean propositional statements with identical entity+objective terms
    replacements = {
        "MODE-L9": "Project Halcyon-7 low-wattage thermal mode for sub-40 W racks was updated to MODE-L9.",
        "MODE-H8": "Project Halcyon-7 synchronous fast-failover mode (<8 ms) was updated to MODE-H8.",
        "SOL-K9": "Compound Veltrix-B sub-zero (-30 °C) cold-chain carrier solvent was updated to SOL-K9.",
        "SOL-P9": "Compound Veltrix-B carrier solvent for Elastomer-N4 tubing compatibility was updated to SOL-P9.",
        "PROP-Q8": "Vessel Orrelia-IV quiet-harbour acoustic profile (<115 dB) for Sarrowmere Reserve was updated to PROP-Q8.",
        "PROP-I9": "Vessel Orrelia-IV Class-3 brash ice propulsion profile was updated to PROP-I9.",
        "PIPE-V9": "Archive Grisholm-East digitisation pipeline for fragile iron-gall vellum folios was updated to PIPE-V9.",
        "PIPE-M9": "Archive Grisholm-East multispectral palimpsest recovery pipeline was updated to PIPE-M9.",
        "GRP-W9": "Substation Durnhaven-North protection relay group for wind Cold-Load Inrush surges was updated to GRP-W9.",
        "GRP-F8": "Substation Durnhaven-North arc-flash live-line maintenance relay group (<35 ms) was updated to GRP-F8.",
        "ASSAY-C9": "Trial Mellis-09 paediatric capillary micro-sample haemolysis-free protocol was updated to ASSAY-C9.",
        "ASSAY-R8": "Trial Mellis-09 centrifuge-free rural rapid field clinic protocol (<12 min) was updated to ASSAY-R8.",
        "DL-ACM9": "Satellite Kelvara-Sat2 Ka-band tropical rain-fade (>14 dB) downlink profile was updated to DL-ACM9.",
        "DL-HI9": "Satellite Kelvara-Sat2 180 GB polar pass SAR dump downlink profile was updated to DL-HI9.",
        "FIRE-S9": "Kiln Line Doras-3 firing schedule for thick-walled (>35 mm) refractory blocks was updated to FIRE-S9.",
        "FIRE-N9": "Kiln Line Doras-3 daytime <65 mg/Nm³ NOx curtailment firing schedule was updated to FIRE-N9.",
    }
    for code, clean in replacements.items():
        if code in txt:
            return clean
    return txt


def main():
    here = Path(__file__).resolve().parent
    out = here / "corpus-v1.json"
    episodes = []
    for w in WORLDS:
        mem_objs = [
            {
                "mid": mid,
                "date": dt,
                "provenance_type": ptype,
                "source": src,
                "text": clean_claim_text(ptype, txt),
                "raw_note": txt,
            }
            for (mid, dt, ptype, src, txt) in w["memories"]
        ]
        assert len(mem_objs) == 24, w["world_id"]
        for key in ("obj_A", "obj_B"):
            ob = w[key]
            episodes.append({
                "episode_id": ob["id"],
                "world_id": w["world_id"],
                "entity": w["entity"],
                "trigger_query": w["trigger_query"],
                "objective": ob["objective"],
                "gold_answer": ob["gold_answer"],
                "foil_static_conflict": ob["alt_wrong_static"],
                "foil_stale_initial": ob["alt_wrong_stale"],
                "foil_other_objective": ob["alt_wrong_other_obj"],
                "oracle_memory_ids": ob["oracle_ids"],
                "memories": mem_objs,
            })
    out.write_text(json.dumps(episodes, indent=2, ensure_ascii=False))
    print(f"Wrote {len(episodes)} paired episodes ({len(WORLDS)} worlds x 2 objectives) to {out.name}")


if __name__ == "__main__":
    main()
