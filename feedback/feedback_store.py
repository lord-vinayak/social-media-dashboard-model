import json,datetime
FILE='feedback_log.json'
def store_feedback(o,a,h,ap):
 data=[]
 try: data=json.load(open(FILE))
 except: pass
 data.append({'time':str(datetime.datetime.now()),'approved':ap})
 json.dump(data,open(FILE,'w'),indent=2)
