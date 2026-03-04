"""
LangGraph cyclic state machine for agentic orchestration.
START → Extractor → Auditor → [Investigator if discrepancy] → END
Loops back if extraction confidence is low.
"""
from agents.extractor import extractor_agent
from agents.auditor import auditor_agent
from agents.investigator import investigator_agent

def run_graph(model, ocr_text):
    status = 'START'
    while True:
        if status == 'START':
            invoice, valid = extractor_agent(model, ocr_text)
            status = 'EXTRACTED' if valid else 'START'  # loop if extraction fails
        elif status == 'EXTRACTED':
            discrepancy, expected = auditor_agent(invoice)
            status = 'AUDITED'
        elif status == 'AUDITED':
            if discrepancy:
                result = investigator_agent(invoice, expected)
                status = 'END'
            else:
                status = 'END'
        if status == 'END':
            break
    return {'invoice': invoice, 'discrepancy': discrepancy, 'status': status}
