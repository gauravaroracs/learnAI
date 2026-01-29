# filename: student_bn.py
# pip install pgmpy

from pgmpy.models import BayesianModel
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Structure (DAG)
model = BayesianModel([('Intelligence','Grade'),
                       ('Difficulty','Grade'),
                       ('Grade','Letter')])

# CPDs
cpd_intel = TabularCPD('Intelligence', 2, [[0.7],[0.3]])  # 0=low, 1=high
cpd_diff  = TabularCPD('Difficulty',  2, [[0.6],[0.4]])   # 0=easy,1=hard

# Grade: 0=C,1=B,2=A given Intelligence, Difficulty (order: I,D)
cpd_grade = TabularCPD('Grade', 3,
    [[0.6, 0.7, 0.4, 0.5],   # C
     [0.3, 0.2, 0.4, 0.3],   # B
     [0.1, 0.1, 0.2, 0.2]],  # A
    evidence=['Intelligence','Difficulty'],
    evidence_card=[2,2])

# Letter quality: 0=bad,1=good given Grade
cpd_letter = TabularCPD('Letter', 2,
    [[0.8, 0.5, 0.2],  # bad
     [0.2, 0.5, 0.8]], # good
    evidence=['Grade'],
    evidence_card=[3])

model.add_cpds(cpd_intel, cpd_diff, cpd_grade, cpd_letter)
model.check_model()

# Inference
infer = VariableElimination(model)

# 1) Prior: P(Grade)
print(infer.query(['Grade']).values)

# 2) Condition: Intelligence=high, Difficulty=hard → P(Grade | I=1, D=1)
print(infer.query(['Grade'], evidence={'Intelligence':1,'Difficulty':1}).values)

# 3) Posterior: Observe Letter=good → P(Grade | Letter=1)
print(infer.query(['Grade'], evidence={'Letter':1}).values)

# 4) Point prediction: argmax Grade given I=1, D=0 (high intelligence, easy course)
post = infer.query(['Grade'], evidence={'Intelligence':1,'Difficulty':0}).values
print(['C','B','A'][post.argmax()])
