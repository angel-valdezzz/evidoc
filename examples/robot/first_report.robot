*** Settings ***
Library    OperatingSystem
Library    evidoc.robot

*** Test Cases ***
Validar solicitud
    Log Step    Solicitud registrada    PASS
    Log Info    Folio de ejemplo: QA-001
    Create File    ${OUTPUT DIR}${/}solicitud.txt    Folio QA-001
    Attach File    ${OUTPUT DIR}${/}solicitud.txt
    Log Step    Evidencia preparada    PASS
