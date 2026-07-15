student_data={
    'ide1':{"name":"Sara","class":"V","subject_integretion":"English,Math,Science"},
'ide2':{"name":"David","class":"V","subject_integretion":"English,Math,Science"},
'ide2':{"name":"Sara","class":"V","subject_integretion":"English,Math,Science"},
'ide2':{"name":"Surya","class":"V","subject_integretion":"English,Math,Science"},   
}
result={}
seen_keys=[]
for  student_id,details in student_data.items():
    unique_keys =(details["name"],details["class"],details["subject_integretion"])
if unique_keys not in seen_keys:
        seen_keys.append(unique_keys)
        result[student_id]=details
for k,v in result.items():
    print(k,":",v)