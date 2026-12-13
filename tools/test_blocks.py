"""Exercise actual BKY event flows with simulated Android components.

This is a logic simulator, not an Android runtime or hardware test.
"""
from pathlib import Path
import xml.etree.ElementTree as E
import json, copy, math, unittest
ROOT=Path(__file__).resolve().parents[1]
S=ROOT/'appinventor/src/appinventor/ai_Mitsu3K/ProjectCarMaintenance'
class App:
 def __init__(self,storage=None):
  self.xml=E.parse(S/'Screen1.bky').getroot()
  for x in self.xml.iter():x.tag=x.tag.split('}')[-1]
  self.props={};self.globals={};self.procs={};self.events={};self.storage=copy.deepcopy(storage or {});self.alerts=[];self.draw=[];self.sounds=0;self.tick=1000
  form=json.loads((S/'Screen1.scm').read_text().split('$JSON')[1].split('|#')[0])
  def comp(c):
   self.props[c['$Name']]={k:True if v=='True' else False if v=='False' else v for k,v in c.items() if not k.startswith('$') and k!='Uuid'}
   for child in c.get('$Components',[]):comp(child)
  comp(form['Properties']);self.props['SpendingCanvas']['Width']=480
  self.props['TypeSpinner']['Selection']='Maintenance';self.props['VehiclePicker']['Selection']='';self.props['ServiceDate']['Instant']='2026-12-13'
  for b in self.xml.findall('block'):
   typ=b.get('type')
   if typ=='global_declaration':self.globals[self.field(b,'NAME')]=self.val(b,'VALUE',{})
   elif typ=='procedures_defnoreturn':self.procs[self.field(b,'NAME')]=b
   elif typ=='component_event':
    m=b.find('mutation');self.events[(m.get('instance_name'),m.get('event_name'))]=b
  self.fire('Screen1','Initialize')
 def field(self,b,name):
  q=b.find("field[@name='%s']"%name);return q.text or '' if q is not None else ''
 def val(self,b,name,env):return self.eval(b.find("value[@name='%s']/block"%name),env)
 def eval(self,b,env):
  if b is None:raise ValueError('Empty expression')
  t=b.get('type');v=lambda n:self.val(b,n,env)
  if t=='text':return self.field(b,'TEXT')
  if t=='math_number':return float(self.field(b,'NUM'))
  if t=='logic_boolean':return self.field(b,'BOOL')=='TRUE'
  if t=='lexical_variable_get':
   name=self.field(b,'VAR');return self.globals[name[7:]] if name.startswith('global ') else env[name]
  if t=='helpers_dropdown':return self.field(b,'OPTION')
  if t in ['lists_create_with','text_join']:
   n=int(b.find('mutation').get('items'));vals=[v('ADD'+str(i)) for i in range(n)]
   return vals if t=='lists_create_with' else ''.join(str(i) for i in vals)
  if t=='text_trim':return str(v('TEXT')).strip()
  if t=='text_replace_all':return str(v('TEXT')).replace(str(v('SEGMENT')),str(v('REPLACEMENT')))
  if t=='lists_length':return len(v('LIST'))
  if t=='lists_select_item':return v('LIST')[int(v('NUM'))-1]
  if t=='lists_is_in':return v('ITEM') in v('LIST')
  if t=='logic_compare':return v('A')==v('B')
  if t=='math_compare':return {'GT':lambda a,c:a>c,'LT':lambda a,c:a<c}[self.field(b,'OP')](float(v('A')),float(v('B')))
  if t=='logic_negate':return not v('BOOL')
  if t=='logic_operation':return (v('A') and v('B')) if self.field(b,'OP')=='AND' else (v('A') or v('B'))
  if t=='math_is_a_number':
   try:
    raw=str(v('NUM'))
    if self.field(b,'OP')=='BASE10':return bool(raw) and all(c in '0123456789' for c in raw)
    return math.isfinite(float(raw))
   except (ValueError,TypeError):return False
  if t=='math_round':return round(float(v('NUM')))
  if t=='math_format_as_decimal':return f'{float(v("NUM")):.{int(v("PLACES"))}f}'
  if t in ['math_add','math_multiply','math_subtract','math_division']:
   a,c=(float(v('NUM0')),float(v('NUM1'))) if t in ['math_add','math_multiply'] else (float(v('A')),float(v('B')))
   return {'math_add':lambda:a+c,'math_multiply':lambda:a*c,'math_subtract':lambda:a-c,'math_division':lambda:a/c}[t]()
  if t=='component_set_get':
   m=b.find('mutation');return self.props[m.get('instance_name')].get(m.get('property_name'),'')
  if t=='component_method':return self.method(b,env)
  raise ValueError('Unsupported expression '+t)
 def method(self,b,env):
  m=b.find('mutation');c=m.get('instance_name');name=m.get('method_name');args=[self.eval(q.find('block'),env) for q in b.findall('value')]
  if c=='Storage':
   if name=='GetValue':return copy.deepcopy(self.storage.get(args[0],args[1]))
   if name=='StoreValue':self.storage[args[0]]=copy.deepcopy(args[1]);return
  if c=='Clock1':
   if name=='SystemTime':self.tick+=1;return self.tick
   return '2026-12-13'
  if c=='SaveSound':self.sounds+=1;return
  if c=='SpendingCanvas':self.draw.append((name,args));return
  if c=='Notice':self.alerts.append((name,args));return
  if c=='ImageFiles':
   if name=='CopyFile':return True
   if name=='MakeFullPath':return ('file:///private/' if args[0]=='Private' else 'file:///storage/emulated/0/')+args[1]
  raise ValueError('Unsupported component method '+c+'.'+name)
 def body(self,b,name,env):self.execute(b.find("statement[@name='%s']/block"%name),env)
 def execute(self,b,env=None):
  env={} if env is None else env
  while b is not None:
   t=b.get('type')
   if t=='lexical_variable_set':
    name=self.field(b,'VAR');value=self.val(b,'VALUE',env)
    if name.startswith('global '):self.globals[name[7:]]=value
    else:env[name]=value
   elif t=='component_set_get':
    m=b.find('mutation');self.props[m.get('instance_name')][m.get('property_name')]=self.val(b,'VALUE',env)
   elif t=='component_method':self.method(b,env)
   elif t=='controls_if':self.body(b,'DO0' if self.val(b,'IF0',env) else 'ELSE',env)
   elif t=='controls_forEach':
    for item in list(self.val(b,'LIST',env)):
     local=dict(env);local[self.field(b,'VAR')]=item;self.body(b,'DO',local)
   elif t=='lists_add_items':self.val(b,'LIST',env).append(self.val(b,'ITEM0',env))
   elif t=='procedures_callnoreturn':
    name=self.field(b,'PROCNAME');p=self.procs[name];params=[a.get('name') for a in p.find('mutation').findall('arg')];args=[self.val(b,'ARG'+str(i),env) for i in range(len(params))];self.body(p,'STACK',dict(zip(params,args)))
   elif t=='controls_closeApplication':pass
   else:raise ValueError('Unsupported statement '+t)
   b=b.find('next/block')
 def fire(self,c,e,**args):self.body(self.events[(c,e)],'DO',args)
 def add_vehicle(self,name):self.props['VehicleInput']['Text']=name;self.fire('AddVehicleButton','Click')
 def save(self,desc='Oil service',mileage='30000',cost='49.95',kind='Maintenance'):
  self.fire('NewButton','Click');self.props['DescriptionInput']['Text']=desc;self.props['MileageInput']['Text']=mileage;self.props['CostInput']['Text']=cost;self.props['TypeSpinner']['Selection']=kind;self.fire('SaveRecordButton','Click')
class LogicTests(unittest.TestCase):
 def setUp(self):self.a=App()
 def test_start_empty_and_no_division_by_zero(self):self.assertEqual(self.a.globals['records'],[]);self.assertTrue(self.a.draw)
 def test_reject_blank_and_duplicate_vehicles(self):
  self.a.add_vehicle('  ');self.a.add_vehicle('1991 Mitsubishi 3000GT');self.a.add_vehicle('1991 Mitsubishi 3000GT');self.assertEqual(len(self.a.globals['vehicles']),1)
 def test_save_requires_vehicle(self):self.a.save();self.assertEqual(len(self.a.globals['records']),0)
 def test_reported_decimal_cost_regression(self):
  self.a.add_vehicle('Car A');self.a.save(desc='oil change',mileage='30000',cost='25.00');self.assertEqual(len(self.a.globals['records']),1);self.assertEqual(self.a.globals['maintenanceTotal'],25)
 def test_valid_record_and_totals(self):
  self.a.add_vehicle('Car A');self.a.save();self.assertEqual(len(self.a.globals['records']),1);self.assertAlmostEqual(self.a.globals['maintenanceTotal'],49.95);self.assertEqual(self.a.sounds,1)
 def test_invalid_values_do_not_save(self):
  self.a.add_vehicle('Car A')
  for d,m,c in [('', '100','3'),('Oil','bad','3'),('Oil','100','bad'),('Oil','-1','3'),('Oil','100','-3'),('Oil','1.5','3')]:self.a.save(d,m,c)
  self.assertEqual(self.a.globals['records'],[])
 def test_zero_cost_and_parts_total(self):
  self.a.add_vehicle('Car A');self.a.save(cost='0');self.a.save(desc='Filter',cost='20',kind='Part');self.assertEqual(self.a.globals['partsTotal'],20);self.assertEqual(len(self.a.globals['records']),2)
 def test_vehicle_filtering(self):
  self.a.add_vehicle('Car A');self.a.save();self.a.add_vehicle('Car B');self.a.save(cost='10');self.assertEqual(len(self.a.globals['filtered']),1);self.assertEqual(self.a.globals['maintenanceTotal'],10)
 def test_restart_persistence(self):
  self.a.add_vehicle('Car A');self.a.save();new=App(self.a.storage);self.assertEqual(len(new.globals['records']),1);self.assertEqual(new.globals['selected'],'Car A')
 def test_deletion_cancel_then_confirm_retains_other_vehicle(self):
  self.a.add_vehicle('Car A');self.a.save();self.a.add_vehicle('Car B');self.a.save();self.a.props['RecordsList']['SelectionIndex']=1;self.a.fire('RecordsList','AfterPicking');self.a.fire('DeleteRecordButton','Click');self.a.fire('Notice','AfterChoosing',choice='Cancel');self.assertEqual(len(self.a.globals['records']),2);self.a.fire('DeleteRecordButton','Click');self.a.fire('Notice','AfterChoosing',choice='Delete');self.assertEqual(len(self.a.globals['records']),1);self.assertEqual(self.a.globals['records'][0][1],'Car A')
 def test_location_arguments_and_stop(self):
  self.a.fire('CaptureLocationButton','Click');self.a.fire('Location1','LocationChanged',latitude=25.8,longitude=-80.3,altitude=1,speed=0);self.assertEqual(self.a.globals['location'],'25.8, -80.3');self.assertFalse(self.a.props['Location1']['Enabled']);self.assertFalse(self.a.props['Clock1']['TimerEnabled'])
 def test_location_timeout_and_denial(self):
  self.a.fire('CaptureLocationButton','Click');self.a.fire('Clock1','Timer');self.assertFalse(self.a.props['Location1']['Enabled']);self.a.fire('CaptureLocationButton','Click');self.a.fire('Screen1','PermissionDenied',permissionName='ACCESS_FINE_LOCATION');self.assertFalse(self.a.props['Location1']['Enabled'])
 def test_navigation_stops_location(self):
  self.a.fire('CaptureLocationButton','Click');self.a.fire('HistoryButton','Click');self.assertFalse(self.a.props['Location1']['Enabled'])
 def test_sound_can_be_disabled(self):
  self.a.add_vehicle('Car A');self.a.props['SoundSwitch']['Checked']=False;self.a.save();self.assertEqual(self.a.sounds,0)
 def test_image_copied_to_private_path(self):
  self.a.props['PhotoPicker']['Selection']='/storage/emulated/0/Pictures/picked.png';self.a.fire('PhotoPicker','AfterPicking');self.assertTrue(self.a.globals['photo'].startswith('file:///private/photos/'))
if __name__=='__main__':unittest.main(verbosity=2)
