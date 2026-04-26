from dataclasses import dataclass
from typing import Dict, List


@dataclass
class RequiredCondition:
    id: str
    description: str
    guidance: str


HOT_WORK_CONDITIONS: List[RequiredCondition] = [
    RequiredCondition(
        id="hw_1",
        description="Area cleared of flammable and combustible materials within 10 metres",
        guidance="A supervisor or competent person has inspected the work area and confirmed no flammable "
                 "materials are present within 10m, or that those present are covered, removed, or protected.",
    ),
    RequiredCondition(
        id="hw_2",
        description="Fire extinguisher on-site and fire watch person trained in its use",
        guidance="At least one appropriate extinguisher is present at the work site and the fire watch "
                 "person holds a current competency in its use.",
    ),
    RequiredCondition(
        id="hw_3",
        description="Work area inspected and permit signed by an authorised supervisor",
        guidance="An authorised supervisor has physically inspected the work area and signed the permit "
                 "before work commences.",
    ),
    RequiredCondition(
        id="hw_4",
        description="Fire watch person assigned, briefed, and on duty for duration of work and 30 minutes after completion",
        guidance="A dedicated fire watch person is named, has been briefed on their responsibilities, "
                 "and will remain on duty for the full duration of hot work and 30 minutes after completion.",
    ),
    RequiredCondition(
        id="hw_5",
        description="Planned start time and duration of hot work specified",
        guidance="The permit specifies when the hot work will start and the estimated duration or end time.",
    ),
]

CONFINED_SPACE_CONDITIONS: List[RequiredCondition] = [
    RequiredCondition(
        id="cs_1",
        description="Atmospheric testing completed for oxygen, flammable gases, and toxic contaminants",
        guidance="Atmospheric testing has been conducted using calibrated equipment. Results are recorded "
                 "for O2 (%), LEL (%), and relevant toxic gases such as H2S and CO.",
    ),
    RequiredCondition(
        id="cs_2",
        description="Atmospheric test results within acceptable limits",
        guidance="O2 between 19.5% and 23.5%, LEL below 10%, and toxic gas readings below applicable "
                 "exposure standards. All results must be documented.",
    ),
    RequiredCondition(
        id="cs_3",
        description="All energy sources isolated and locked out",
        guidance="All mechanical, electrical, hydraulic, and pneumatic energy sources have been isolated "
                 "and locked by a competent person. LOTO reference number documented.",
    ),
    RequiredCondition(
        id="cs_4",
        description="Standby person assigned, briefed, and positioned at the entry point",
        guidance="A dedicated standby person is named, has been briefed on emergency procedures, and will "
                 "remain at the entry point for the full duration of entry. The standby person must not enter.",
    ),
    RequiredCondition(
        id="cs_5",
        description="Rescue equipment on-site including retrieval harness and lines",
        guidance="Non-entry rescue equipment including a full-body retrieval harness and rescue lines are "
                 "present at the entry point and have been inspected before entry.",
    ),
    RequiredCondition(
        id="cs_6",
        description="Emergency response plan reviewed with all members of the entry team",
        guidance="The emergency response procedure has been reviewed with everyone involved in the entry, "
                 "including what to do if the entrant requires assistance or becomes incapacitated.",
    ),
]

PERMIT_REQUIREMENTS: Dict[str, List[RequiredCondition]] = {
    "hot_work": HOT_WORK_CONDITIONS,
    "confined_space": CONFINED_SPACE_CONDITIONS,
}
