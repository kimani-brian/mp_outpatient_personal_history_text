{
    'name': 'Outpatient Personal History - Free Text',
    'version': '19.0.1.0.0',
    'category': 'Medical',
    'summary': 'Appetite, Sleep, Bladder and Bowel Habits as free-text fields on the Outpatient Evaluation',
    'description': """
Outpatient Personal History - Free Text
=======================================
Replaces the Appetite, Sleep, Bladder and Bowel Habits checkboxes in the
Personal History section of the Outpatient Evaluation tab (HMS appointment)
with free-text fields so clinicians can record detailed qualitative
observations. The Outpatient Evaluation Chart PDF prints the new values.
""",
    'author': 'MobiPine Limited',
    'website': 'https://mobipine.com',
    'depends': ['mp_outpatient_evaluation'],
    'data': [
        'views/hms_appointment_view.xml',
        'report/report_outpatient_evaluation.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
