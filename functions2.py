#Generates list of appointments
def list_of_appointments(number_of_appointments):
    appointments=[]
    for i in range(1,number_of_appointments + 1):
        appointments.append("APP"+str(i))
    return appointments

def list_of_timeslots(num_timeslots):
    timeslots = [i for i in range(0,num_timeslots)]
    return timeslots

def list_of_sessions(num_sessions):
    sessions = [i for i in range(0,num_sessions)]
    return sessions

def session_timeslots(SESSIONS, num_timeslots):
    session_TS = {}
    counter = 0
    for q in SESSIONS:
        session_TS[q] = [i for i in range(counter,counter + round(num_timeslots/len(SESSIONS)))]
        counter += round(num_timeslots/len(SESSIONS))
    return session_TS

def clin_list(num_clins):
    clins=[]
    for i in range(1,num_clins + 1):
        clins.append("CLIN_"+str(i))
    return clins

def mode_list(num_modes):
    modes = []
    for i in range(1,num_modes+1):
        modes.append("MODE"+str(i))
    return modes

import random

def duration_gen(APPS, MODES,len_TS):
    durations = {APPS[i]:{MODES[j]:round(random.uniform(1*(30/len_TS),2*(30/len_TS))) for j in range(0,len(MODES))} for i in range(0,len(APPS))}
    return durations

def ppref_gen(APPS, MODES, SESSIONS):
    ppref = {APPS[i]:{MODES[j]:{SESSIONS[k]:0 for k in range(0,len(SESSIONS))} for j in range(0,len(MODES))} for i in range(0,len(APPS))}
    for a in APPS:
        ppref_list=[]
        for m in MODES:
            for q in SESSIONS:
                ppref_temp = round(random.uniform(0,1),5)
                if ppref_temp not in ppref_list:
                    ppref[a][m][q] = ppref_temp
                    ppref_list.append(ppref[a][m][q])
                else:
                    while ppref_temp in ppref_list:
                        ppref_temp = round(random.uniform(0,1),5)
                    ppref[a][m][q] = ppref_temp
                    ppref_list.append(ppref[a][m][q])
    return ppref

def ppref_gen_U05(APPS, MODES, SESSIONS):
    ppref = {APPS[i]:{MODES[j]:{SESSIONS[k]:0 for k in range(0,len(SESSIONS))} for j in range(0,len(MODES))} for i in range(0,len(APPS))}
    for a in APPS:
        ppref_list=[]
        for m in MODES:
            for q in SESSIONS:
                ppref_temp = round(random.uniform(0,5),5)
                if ppref_temp not in ppref_list:
                    ppref[a][m][q] = ppref_temp
                    ppref_list.append(ppref[a][m][q])
                else:
                    while ppref_temp in ppref_list:
                        ppref_temp = round(random.uniform(0,1),5)
                    ppref[a][m][q] = ppref_temp
                    ppref_list.append(ppref[a][m][q])
    return ppref

def ppref_gen_bin(APPS, MODES, SESSIONS):
    ppref = {APPS[i]:{MODES[j]:{SESSIONS[k]:0 for k in range(0,len(SESSIONS))} for j in range(0,len(MODES))} for i in range(0,len(APPS))}
    for a in APPS:
        ppref_list=[]
        for m in MODES:
            for q in SESSIONS:
                ppref_temp = round(random.uniform(0,1))
                if ppref_temp not in ppref_list:
                    ppref[a][m][q] = ppref_temp
                    ppref_list.append(ppref[a][m][q])
                else:
                    while ppref_temp in ppref_list:
                        ppref_temp = round(random.uniform(0,1))
                    ppref[a][m][q] = ppref_temp
                    ppref_list.append(ppref[a][m][q])
    return ppref

def cpref_gen(APPS, MODES, SESSIONS):
    cpref = {APPS[i]:{MODES[j]:{SESSIONS[k]:0 for k in range(0,len(SESSIONS))} for j in range(0,len(MODES))} for i in range(0,len(APPS))}
    for a in APPS:
        cpref_list=[]
        for m in MODES:
            for q in SESSIONS:
                cpref_temp = round(random.uniform(0,1),5)
                if cpref_temp not in cpref_list:
                    cpref[a][m][q] = cpref_temp
                    cpref_list.append(cpref[a][m][q])
                else:
                    while cpref_temp in cpref_list:
                        cpref_temp = round(random.uniform(0,1),5)
                    cpref[a][m][q] = cpref_temp
                    cpref_list.append(cpref[a][m][q])
    return cpref

def cpref_gen_U05(APPS, MODES, SESSIONS):
    cpref = {APPS[i]:{MODES[j]:{SESSIONS[k]:0 for k in range(0,len(SESSIONS))} for j in range(0,len(MODES))} for i in range(0,len(APPS))}
    for a in APPS:
        cpref_list=[]
        for m in MODES:
            for q in SESSIONS:
                cpref_temp = round(random.uniform(0,5),5)
                if cpref_temp not in cpref_list:
                    cpref[a][m][q] = cpref_temp
                    cpref_list.append(cpref[a][m][q])
                else:
                    while cpref_temp in cpref_list:
                        cpref_temp = round(random.uniform(0,1),5)
                    cpref[a][m][q] = cpref_temp
                    cpref_list.append(cpref[a][m][q])
    return cpref

def cpref_gen_bin(APPS, MODES, SESSIONS):
    cpref = {APPS[i]:{MODES[j]:{SESSIONS[k]:0 for k in range(0,len(SESSIONS))} for j in range(0,len(MODES))} for i in range(0,len(APPS))}
    for a in APPS:
        cpref_list=[]
        for m in MODES:
            for q in SESSIONS:
                cpref_temp = round(random.uniform(0,1))
                if cpref_temp not in cpref_list:
                    cpref[a][m][q] = cpref_temp
                    cpref_list.append(cpref[a][m][q])
                else:
                    while cpref_temp in cpref_list:
                        cpref_temp = round(random.uniform(0,1),5)
                    cpref[a][m][q] = cpref_temp
                    cpref_list.append(cpref[a][m][q])
    return cpref

def prec_rel_gen_TS(APPS,delay,NC):
    PrecRelsList = []
    PrecRel_TS = {APPS[i]:{APPS[j]:0 for j in range(0,len(APPS))} for i in range(0,len(APPS))}
    while len(PrecRelsList)<round(NC*len(APPS)):
        randnum = round(random.uniform(1,len(APPS)-1))
        if PrecRel_TS[APPS[randnum-1]][APPS[randnum]] == 0:
            if randnum-2 not in PrecRelsList:
                PrecRel_TS[APPS[randnum-1]][APPS[randnum]] = delay
                PrecRelsList.append(APPS[randnum-1])
    return PrecRel_TS

def urg_gen(APPS):
    Urg = {APPS[i]:0 for i in range(0,len(APPS))}
    urg_list=[]
    for a in APPS:
        urg_temp = round(random.uniform(0,1),5)
        if urg_temp not in urg_list:
            Urg[a] = urg_temp
            urg_list.append(Urg[a])
        else:
            while urg_temp in urg_list:
                urg_temp = round(random.uniform(0,1),5)
            Urg[a] = urg_temp
            urg_list.append(Urg[a])
    return Urg

def list_of_appointments_seq(number_of_appointments, num_breaks, num_clins):
    appointments = []
    for i in range(1,num_clins+1):
        appointments.append('APPSOURCE_C'+str(i))
    for i in range(1,number_of_appointments + 1):
        appointments.append("APP"+str(i))
    for i in range(1, num_clins+1):
        for j in range(1, num_breaks + 1):
            appointments.append('BREAK'+str(j)+'_C'+str(i))
    return appointments

def dummy_apps(num_breaks, num_clins):
    dummy = []
    for i in range(1,num_clins+1):
        dummy.append('APPSOURCE_C'+str(i))
    for i in range(1, num_clins+1):
        for j in range(1, num_breaks + 1):
            dummy.append('BREAK'+str(j)+'_C'+str(i))
    return dummy

def break_list(num_breaks, num_clins):
    breaks = []
    for i in range(1, num_clins+1):
        for j in range(1, num_breaks + 1):
            breaks.append('BREAK'+str(j)+'_C'+str(i))
    return breaks

def clin_sources(CLINICIANS, num_clins):
    i=1
    sources={}
    for c in CLINICIANS:
        sources[c] = "APPSOURCE_C"+str(i)
        i += 1
    return sources

def break_sessions(ALL_BREAKS, SESSIONS):
    break_sess = {}
    counter = 0
    for b in ALL_BREAKS:
        break_sess[b] = SESSIONS[counter]
        if counter > len(SESSIONS)-2:
            counter = 0
        else:
            counter += 1
    return break_sess

#Dictionary merge function - https://www.geeksforgeeks.org/python-merging-two-dictionaries/
def Merge(dict1, dict2):
    res = {**dict1, **dict2}
    return res

def seq_dur(duration, DUMMY_APPS, MODES, time_conv):
    real_durations = {}
    for d in duration:
        real_durations[d] = {k:(v*time_conv) for k, v in duration[d].items() }

    dur_dum = {'APPSOURCE_C1':0,'APPSOURCE_C2':0,'BREAK1_C1':0,'BREAK1_C2':0,'BREAK2_C1':0,'BREAK2_C2':0,'BREAK3_C1':0,'BREAK3_C2':0,'BREAK4_C1':0,'BREAK4_C2':0,'APPSINK':0}
    for a in DUMMY_APPS:
        for m in MODES:
            dummy_durations = {DUMMY_APPS[k]:{MODES[l]:0 for l in range(0,len(MODES))} for k in range(0,len(DUMMY_APPS))}
    for a in DUMMY_APPS:
        for m in MODES:
            dummy_durations[a][m] = dur_dum[a]
    duration = Merge(real_durations, dummy_durations)
    return duration

#Will need to change
def prec_rel_gen_seq(PrecRel_TS, time_conv):
    PrecRel_Seq = {}
    for p in PrecRel_TS:
        PrecRel_Seq[p] = {k:(v*time_conv) for k, v in PrecRel_TS[p].items()}
    return PrecRel_Seq


#Save data
import csv
def save_solution_DT(APPS, MODES, SESSIONS, SESS_TIMES, x_var, duration, ppref, cpref, Urg, myModel, Run,num_apps, instance_type):
    file = open('D:\\Programming\\Seminar OM\\paper\\output\\'+instance_type+'_TS_'+str(Run)+'.csv','w')
    writer = csv.writer(file)
    datatitles = ['Appointment', 'Mode', 'Time', 'Duration', 'Patient_Pref', 'Clinician_Pref','Comp cpu time','Comp time','Objective','Urgency']
    writer.writerow(datatitles)
    for a in APPS:
        for m in MODES:
            for q in SESSIONS:
                for t in SESS_TIMES[q]:
                    if x_var[(a,m,t)].value() == 1:
                        data = [a,m,t, duration[a][m],ppref[a][m][q],cpref[a][m][q],myModel.solutionCpuTime, myModel.solutionTime,value(myModel.objective),Urg[a]]
                        writer.writerow(data)
    file.close()
    

def save_solution_FB(PREC_REL_APPS, MODES, SESSIONS, y_var, s_var, duration, ppref, cpref, Urg, myModel, Run, num_apps, instance_type):
    file = open('C:\\Users\\c1621678\\ts_vs_seq\\output\\'+instance_type+'_Seq_'+str(Run)+'.csv','w')
    writer = csv.writer(file)
    datatitles = ['Appointment', 'Mode', 'Time', 'Duration', 'Patient_Pref', 'Clinician_Pref','Comp cpu time','Comp time','Objective', 'Urgency']
    writer.writerow(datatitles)
    for a in PREC_REL_APPS:
        for m in MODES:
            for q in SESSIONS:
                if y_var[(a,m,q)].value() > 0:
                    data = [a,m,s_var[(a)].value(), duration[a][m],ppref[a][m][q],cpref[a][m][q],myModel.solutionCpuTime,myModel.solutionTime,value(myModel.objective),Urg[a]]
                    writer.writerow(data)
    file.close()

#Constraints - DT
from pulp import * 

def DT_con_1(a, x_var, MODES, TIMESLOTS):
    return lpSum(x_var[(a,m,t)] for m in MODES for t in TIMESLOTS) <= 1

def DT_con_2(a, b, x_var, MODES, TIMESLOTS, PrecRel_TS):
    return lpSum(x_var[(a,m,t)]*(t + PrecRel_TS[a][b]) for t in TIMESLOTS for m in MODES) <= lpSum(t*x_var[(b,m,t)] for t in TIMESLOTS for m in MODES)

def DT_con_3(c, t, x_var, APPS, MODES, ClinR, duration):
    return lpSum(ClinR[a][m][c]*(lpSum(x_var[(a,m,tau)] for tau in range(max(0, t-duration[a][m]+1), t+1))) for a in APPS for m in MODES) <= 1

def DT_con_4(a, q, x_var, MODES, SESS_TIMES, duration):
    return lpSum((t+duration[a][m])*x_var[(a,m,t)] for m in MODES for t in SESS_TIMES[q]) <= SESS_TIMES[q][-1] + 1

def DT_con_5(a, b, x_var, MODES, TIMESLOTS):
    return lpSum(x_var[(a,m,t)] for m in MODES for t in TIMESLOTS) - lpSum(x_var[(b,m,t)] for m in MODES for t in TIMESLOTS) >= 0

#Constraints - FB
def FB_con_1(a, b, c, x_var, y_var, MODES_CLIN, SESSIONS):
    return lpSum(x_var[(a,b,m)] for m in MODES_CLIN[c]) + lpSum(x_var[(b,a,m)] for m in MODES_CLIN[c]) <= lpSum(y_var[(a,m,q)] for m in MODES_CLIN[c] for q in SESSIONS)

def FB_con_2(a,b,c, x_var, y_var, MODES_CLIN, SESSIONS):
    return lpSum(x_var[(a,b,m)] for m in MODES_CLIN[c]) + lpSum(x_var[(b,a,m)] for m in MODES_CLIN[c]) <= lpSum(y_var[(b,m,q)] for m in MODES_CLIN[c] for q in SESSIONS)

def FB_con_3(a,b,c, x_var, y_var, MODES_CLIN, SESSIONS):
    return lpSum(x_var[(a,b,m)] for m in MODES_CLIN[c]) + lpSum(x_var[(b,a,m)] for m in MODES_CLIN[c]) >= lpSum(y_var[(a,m,q)] for m in MODES_CLIN[c] for q in SESSIONS) + lpSum(y_var[(b,m,q)] for m in MODES_CLIN[c] for q in SESSIONS) - 1

def FB_con_4(a,b,e, x_var, MODES):
    return lpSum(x_var[(a,b,m)] for m in MODES) + lpSum(x_var[(b,e,m)] for m in MODES) - lpSum(x_var[(a,e,m)] for m in MODES) <=1

def FB_con_5(a,m, x_var, y_var, SESSIONS, APPS):
    return lpSum(y_var[(a,m,q)] for q in SESSIONS) <= lpSum(x_var[(a,b,m)] for b in APPS if a!=b)

def FB_con_6(a,m,x_var, y_var, APPS, SESSIONS, Big_M_1):
    return lpSum(y_var[(a,m,q)] for q in SESSIONS) >= ((lpSum(x_var[(a,b,m)] for b in APPS if a!=b))/Big_M_1)

def FB_con_7(a, y_var, MODES, SESSIONS):
    return lpSum(y_var[(a,m,q)] for m in MODES for q in SESSIONS) <= 1

def FB_con_8(a,c,m,q, y_var, x_var, SESSION_LOWER_BREAKS, MODES):
    return y_var[(a,m,q)] <= lpSum(x_var[(SESSION_LOWER_BREAKS[q][c],a,n)] for n in MODES)

def FB_con_9(a,m,c,q, x_var, y_var, SESSION_UPPER_BREAKS):
    return y_var[(a,m,q)] <= x_var[(a,SESSION_UPPER_BREAKS[q][c],m)]

def FB_con_10(a,m,q,c, x_var, y_var, SESSION_LOWER_BREAKS, MODES, SESSION_UPPER_BREAKS):
    return y_var[(a,m,q)] >= lpSum(x_var[(SESSION_LOWER_BREAKS[q][c],a,n)] for n in MODES) + x_var[(a,SESSION_UPPER_BREAKS[q][c],m)] - 1

def FB_con_11(a, s_var, x_var, z_var, APPS, MODES, SESSION_UPPER_BREAKS, CLINICIANS, SESSIONS, MODES_CLIN, duration, time_per_session):
    return s_var[(a)] == lpSum(x_var[(b,a,m)]*duration[b][m] for b in APPS if a!=b for m in MODES) + lpSum((time_per_session*lpSum(x_var[(SESSION_UPPER_BREAKS[q][c],a,m)] for m in MODES_CLIN[c]) - z_var[(a,c,q)]) for c in CLINICIANS for q in SESSIONS)

def FB_con_12(a,c,q, z_var, y_var, PREC_REL_APPS, MODES_CLIN, duration):
    return z_var[(a,c,q)] <= lpSum(duration[b][m]*y_var[(b,m,q)] for b in PREC_REL_APPS if a!=b for m in MODES_CLIN[c])

def FB_con_13(a,c,q, z_var, x_var, SESSION_UPPER_BREAKS, MODES_CLIN, Big_M_2):
    return z_var[(a,c,q)] <= Big_M_2*lpSum(x_var[(SESSION_UPPER_BREAKS[q][c],a,m)] for m in MODES_CLIN[c])

def FB_con_14(a,c,q,y_var, z_var, x_var, PREC_REL_APPS, MODES_CLIN, SESSION_UPPER_BREAKS, duration, Big_M_2 ):
    return z_var[(a,c,q)] >= lpSum(duration[b][m]*y_var[(b,m,q)] for b in PREC_REL_APPS if a!=b for m in MODES_CLIN[c]) + (Big_M_2*(lpSum(x_var[(SESSION_UPPER_BREAKS[q][c],a,m)] for m in MODES_CLIN[c]) - 1))

def FB_con_15(c,q, y_var, PREC_REL_APPS, MODES_CLIN, SESSIONS, duration, total_hours):
    return lpSum(duration[a][m]*y_var[(a,m,q)] for a in PREC_REL_APPS for m in MODES_CLIN[c]) <= total_hours/len(SESSIONS)

def FB_con_16(b, c, y_var, MODES_CLIN, SESSIONS):
    return lpSum(y_var[(b,m,q)] for m in MODES_CLIN[c] for q in SESSIONS) == 1

def FB_con_17(c,a,x_var, MODES_CLIN, final_break):
    return lpSum(x_var[(final_break[c],a,m)] for m in MODES_CLIN[c]) == 0

def FB_con_18(a,b, s_var, y_var, MODES, SESSIONS, PrecRel_Seq):
    return s_var[(b)] - s_var[(a)] >= PrecRel_Seq[a][b]*lpSum(y_var[(a,m,q)] for m in MODES for q in SESSIONS)

def FB_con_19(c, y_var, MODES_CLIN, SESSIONS, clin_sources):
    return lpSum(y_var[(clin_sources[c]),m,q] for m in MODES_CLIN[c] for q in SESSIONS) == 1

def FB_con_20(a,c, x_var, MODES_CLIN, clin_sources):
    return lpSum(x_var[(a,clin_sources[c],m)] for m in MODES_CLIN[c]) == 0

def FB_con_21(a,b,y_var, MODES, SESSIONS):
    return lpSum(y_var[(a,m,q)] for m in MODES for q in SESSIONS) - lpSum(y_var[(b,m,q)] for m in MODES for q in SESSIONS) == 0