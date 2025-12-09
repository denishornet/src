Run = 9

num_apps = 70
num_timeslots = 28
num_sessions = 4
total_hours = 14
num_clins = 2
num_breaks = 4 #Per clin
num_modes = 5
pr_delay_TS = 7
ClinWeight = 0.5
PatWeight = 0.5
UrgWeight = 1
len_TS = 30
time_conv = len_TS/60

import random
random.seed(Run)
import pulp
solver = pulp.GUROBI_CMD(timeLimit=7200,options=[("MIPgap", 0),("IntFeasTol",1e-9)])
from pulp import *
import csv
import pandas as pd
# Imports functions from script
import sys
sys.path.append('src')
from functions2 import *
# from constraint_functions import *

# DEFINE SETS:
# Appointments to be scheduled
APPS = list_of_appointments(num_apps)

# Time slots - 14 (one day)
TIMESLOTS = list_of_timeslots(num_timeslots)

#Sessions
SESSIONS = list_of_sessions(num_sessions)
time_per_session = total_hours/len(SESSIONS)
SESS_TIMES = session_timeslots(SESSIONS,num_timeslots)

# Clinicians & their modes
CLINICIANS = clin_list(num_clins)
MODES = mode_list(num_modes)
ClinR = {APPS[i]:{'MODE1':{'CLIN_1':1, 'CLIN_2':0}, 'MODE2':{'CLIN_1':1, 'CLIN_2':0}, 'MODE3':{'CLIN_1':1, 'CLIN_2':0}, 'MODE4':{'CLIN_1':0, 'CLIN_2':1}, 'MODE5':{'CLIN_1':0, 'CLIN_2':1}} for i in range(0,len(APPS))}

# DEFINE DICTIONARIES
# Durations - from pickle - need to edit when change #APPS or modes
duration = duration_gen(APPS, MODES,len_TS)

# Patient preferences
ppref = ppref_gen(APPS, MODES, SESSIONS)

# Clinician preferences
cpref = cpref_gen(APPS, MODES, SESSIONS)

# Urgency
Urg = urg_gen(APPS)

#Precedence relations 
PrecRel_TS = prec_rel_gen_TS(APPS,pr_delay_TS, 0.06)

# MODEL BUILD
# Define decision variables
x_var = LpVariable.dicts("AppAssigned",[(a,m,t) for a in APPS for m in MODES for t in TIMESLOTS], lowBound = 0, upBound = 1, cat = "Binary")

myModel = LpProblem("TelemedicineSchedulingProblem", LpMaximize)

# Define objective function
myModel += lpSum(x_var[(a,m,t)]*((PatWeight*ppref[a][m][q]) + (ClinWeight*cpref[a][m][q]) + (UrgWeight*Urg[a])) for a in APPS for m in MODES for q in SESSIONS for t in SESS_TIMES[q])

# DEFINE CONSTRAINTS
# Constraint 1: Each app scheduled once
for a in APPS:
    myModel += DT_con_1(a, x_var, MODES, TIMESLOTS)

# Constraint 2: Ensures precedence relations followed
for a in APPS:
    for b in APPS:
        if PrecRel_TS[a][b] != 0:
            myModel += DT_con_2(a, b, x_var, MODES, TIMESLOTS, PrecRel_TS)

# Constraint 3: Ensures clinicians not doing more than one app at once
for c in CLINICIANS:
    for t in TIMESLOTS:
        myModel += DT_con_3(c, t, x_var, APPS, MODES, ClinR, duration)
        
# Constraint 4: Prevents overunning past end of last timeslot for each session (morning & afternoon for each day)
for a in APPS:
    for q in SESSIONS:
        myModel += DT_con_4(a, q, x_var, MODES, SESS_TIMES, duration)

# Constraint 5: Prevents app b being scheduled in prec rel if app a
for a in APPS:
    for b in APPS:
        if PrecRel_TS[a][b] != 0:
            myModel += DT_con_5(a, b, x_var, MODES, TIMESLOTS)

# Solve model
myModel.solve(solver)

solutionTime = []
solutionTime.append(myModel.solutionTime)

cpuTime =[]
cpuTime.append(myModel.solutionCpuTime)

objective = []
objective.append(value(myModel.objective))

instance_type = 'A70'
#Save solution
save_solution_DT(APPS, MODES, SESSIONS, SESS_TIMES, x_var, duration, ppref, cpref, Urg, myModel, Run, num_apps,instance_type)
