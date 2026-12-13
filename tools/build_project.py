#!/usr/bin/env python3
"""Generate the editable MIT App Inventor project using standard Designer and Blocks files."""
from pathlib import Path
import xml.etree.ElementTree as E
import json, math, wave, struct, zipfile, itertools, shutil
BASE=Path(__file__).resolve().parents[1]
TOOL=BASE.parent/'appinventor-toolchain/appinventor'
DEST=BASE/'appinventor'
PKG=DEST/'src/appinventor/ai_Mitsu3K/ProjectCarMaintenance'
PKG.mkdir(parents=True,exist_ok=True);(DEST/'assets').mkdir(exist_ok=True);(DEST/'youngandroidproject').mkdir(exist_ok=True)
meta=json.loads((TOOL/'build/components/simple_components.json').read_text())
versions={c['name']:str(c['version']) for c in meta}
types={};uu=itertools.count(1001)
def C(typ,name,children=None,**props):
 types[name]=typ
 obj={'$Name':name,'$Type':typ,'$Version':versions[typ],'Uuid':str(next(uu))}
 obj.update({k:('True' if v else 'False') if isinstance(v,bool) else str(v) for k,v in props.items()})
 if children:obj['$Components']=children
 return obj
NAVY='&HFF142D40';TEAL='&HFF207A70';BG='&HFFF4F6F6';INK='&HFF142D40';WHITE='&HFFFFFFFF'
def label(name,text,size=16,**p):return C('Label',name,Text=text,FontSize=size,TextColor=INK,Width=-2,**p)
def button(name,text,**p):return C('Button',name,**dict(dict(Text=text,BackgroundColor=TEAL,TextColor=WHITE,FontSize=16,Height=48,Width=-2,Shape=1),**p))
def box(name,hint,**p):return C('TextBox',name,Hint=hint,FontSize=16,Width=-2,BackgroundColor=WHITE,**p)
def section(name,children,**p):return C('VerticalArrangement',name,children,Width=-2,AlignHorizontal=1,**p)
header=C('HorizontalArrangement','Header',[
 C('Image','Logo',Picture='car.png',Width=60,Height=48),label('AppTitle','PROJECT CAR\nMAINTENANCE',19,FontBold=True)],Width=-2,Height=70,AlignVertical=2)
nav=C('HorizontalArrangement','Navigation',[
 button('GarageButton','Garage',Width=-1033),button('NewButton','Add record',Width=-1033),button('HistoryButton','History',Width=-1033)],Width=-2)
garage=section('GaragePanel',[
 label('GarageTitle','Your garage',22,FontBold=True),label('GarageHelp','Add a vehicle, then select it to view its history.'),
 box('VehicleInput','Vehicle name: e.g. 1991 Mitsubishi 3000GT'),button('AddVehicleButton','Add vehicle'),
 C('ListPicker','VehiclePicker',Text='Choose a vehicle',Width=-2,Height=50,FontSize=17,BackgroundColor=NAVY,TextColor=WHITE),
 label('SummaryLabel','No vehicle selected.'),label('ChartTitle','Recorded spending in USD',18,FontBold=True),
 C('Canvas','SpendingCanvas',Width=-2,Height=170,BackgroundColor=WHITE,PaintColor=TEAL,LineWidth=24,FontSize=14,TextAlignment=0),
 label('ChartCaption','Maintenance is teal. Parts are gold. Bars share the same scale.',13),
 C('CheckBox','SoundSwitch',Text='Play a short sound after saving',Checked=True,FontSize=15),
 label('PrivacyLabel','Records stay on this phone. No account or cloud service. Uninstalling clears records.',13),
 button('AboutButton','Help and privacy')])
form=section('RecordPanel',[
 label('FormTitle','Add a record',22,FontBold=True),label('RecordVehicleLabel','Select a vehicle in Garage first.'),
 C('Spinner','TypeSpinner',ElementsFromString='Maintenance,Part',Width=-2,Height=48,FontSize=16),
 C('DatePicker','ServiceDate',Text='Choose service date',Width=-2,Height=48,FontSize=16),
 label('DateLabel','Date'),box('MileageInput','Mileage (whole miles)',NumbersOnly=True),
 box('DescriptionInput','Repair description or part name',MultiLine=True,Height=82),
 box('CostInput','Cost in USD (e.g. 49.95)',NumbersOnly=True),box('NotesInput','Part number, supplier, and notes',MultiLine=True,Height=74),
 button('CaptureLocationButton','Attach current location (optional)'),
 label('LocationLabel','No location attached.',13),
 C('ImagePicker','PhotoPicker',Text='Attach part / receipt image (optional)',Width=-2,Height=48,FontSize=15),
 C('Image','RecordImage',Width=-2,Height=150,Picture='car.png',ScalePictureToFit=True),
 button('ClearAttachmentsButton','Clear attachments'),button('SaveRecordButton','Save record'),button('CancelRecordButton','Cancel')],Visible=False)
history=section('HistoryPanel',[
 label('HistoryTitle','Saved records',22,FontBold=True),label('HistoryVehicleLabel','Select a vehicle in Garage first.'),
 C('ListView','RecordsList',Width=-2,Height=250,TextSize=16,BackgroundColor=WHITE,TextColor=INK,ShowFilterBar=True),
 label('DetailLabel','Tap a record to read its details.'),
 C('Image','DetailImage',Width=-2,Height=160,Picture='car.png',ScalePictureToFit=True),
 button('DeleteRecordButton','Delete selected record',BackgroundColor='&FFAA3333' if False else '&HFF9D3939')],Visible=False)
root=C('Form','Screen1',[header,nav,label('StatusLabel','Welcome. Add your first vehicle to get started.',14),garage,form,history,
 C('File','ImageFiles',DefaultScope='Private'),C('TinyDB','Storage',Namespace='ProjectCarMaintenance_v1'),C('Notifier','Notice'),C('Clock','Clock1',TimerEnabled=False,TimerInterval=20000,TimerAlwaysFires=False),
 C('Clock','ChartClock',TimerEnabled=True,TimerInterval=500,TimerAlwaysFires=False),C('Sound','SaveSound',Source='save.wav',MinimumInterval=250),C('LocationSensor','Location1',Enabled=False,TimeInterval=1000,DistanceInterval=0)],
 AppName='Project Car Maintenance',Title='Project Car Maintenance',Sizing='Responsive',Scrollable=True,BackgroundColor=BG,
 Theme='AppTheme.Light.DarkActionBar',PrimaryColor=NAVY,PrimaryColorDark=NAVY,AccentColor=TEAL,
 ScreenOrientation='portrait',ShowListsAsJson=True,VersionCode=2,VersionName='1.0.1',Icon='icon.png')
# Form is special: a component metadata version is valid but root UUID is zero.
root['Uuid']='0'
formjson={'authURL':['ai2.appinventor.mit.edu'],'YaVersion':'240','Source':'Form','Properties':root}
(PKG/'Screen1.scm').write_text('#|\n$JSON\n'+json.dumps(formjson,separators=(',',':'))+'\n|#\n')
(DEST/'youngandroidproject/project.properties').write_text('''main=appinventor.ai_Mitsu3K.ProjectCarMaintenance.Screen1
name=ProjectCarMaintenance
assets=../assets
source=../src
build=../build
icon=icon.png
versioncode=2
versionname=1.0.1
useslocation=True
androidminsdk=21
actionbar=true
sizing=Responsive
showlistsasjson=True
theme=AppTheme.Light.DarkActionBar
color.primary=&HFF142D40
color.primary.dark=&HFF142D40
color.accent=&HFF207A70
''')
# Original vector artwork. The PNGs are rasterized from this code-native SVG.
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><rect width="256" height="256" rx="48" fill="#142D40"/><path d="M40 150 L58 115 L85 87 L167 87 L194 115 L214 150 L214 181 L40 181 Z" fill="#BFD7CF"/><path d="M91 100 L76 124 L181 124 L160 100 Z" fill="#207A70"/><circle cx="73" cy="176" r="22" fill="#142D40"/><circle cx="183" cy="176" r="22" fill="#142D40"/><circle cx="73" cy="176" r="10" fill="white"/><circle cx="183" cy="176" r="10" fill="white"/><path d="M52 143 H78 M179 143 H204" stroke="white" stroke-width="9"/></svg>'''
(DEST/'assets/car.svg').write_text(svg)
if not (DEST/'assets/car.png').exists():
 import cairosvg
 for name,size in [('car.png',256),('icon.png',256)]:cairosvg.svg2png(bytestring=svg.encode(),write_to=str(DEST/'assets'/name),output_width=size,output_height=size)
with wave.open(str(DEST/'assets/save.wav'),'wb') as w:
 w.setparams((1,2,22050,0,'NONE','not compressed'))
 w.writeframes(b''.join(struct.pack('<h',int(7000*math.sin(2*math.pi*(660 if i<2205 else 880)*i/22050)*max(0,1-i/5500))) for i in range(5500)))
# Small composable builders preserve real editable Blockly blocks, not a WebViewer wrapper.
ids=itertools.count(1)
def B(typ,fields=None,values=None,stmts=None,mutation=None):
 b=E.Element('block',type=typ,id='pcm_'+str(next(ids)))
 if mutation is not None:
  if isinstance(mutation,dict):E.SubElement(b,'mutation',{k:str(v) for k,v in mutation.items()})
  else:b.append(mutation)
 for k,v in (fields or {}).items():E.SubElement(b,'field',name=k).text=str(v)
 for k,v in (values or {}).items():E.SubElement(b,'value',name=k).append(v)
 for k,v in (stmts or {}).items():
  if v is not None:E.SubElement(b,'statement',name=k).append(v)
 return b
def chain(*bs):
 bs=[b for b in bs if b is not None]
 for a,b in zip(bs,bs[1:]):E.SubElement(a,'next').append(b)
 return bs[0] if bs else None
def txt(v):return B('text',{'TEXT':v})
def num(v):return B('math_number',{'NUM':v})
def boolean(v):return B('logic_boolean',{'BOOL':'TRUE' if v else 'FALSE'})
def get(v):return B('lexical_variable_get',{'VAR':v})
def glob(v):return get('global '+v)
def setv(v,value):return B('lexical_variable_set',{'VAR':v},{'VALUE':value})
def setg(v,value):return setv('global '+v,value)
def lst(*items):return B('lists_create_with',values={f'ADD{i}':v for i,v in enumerate(items)},mutation={'items':len(items)})
def join(*items):return B('text_join',values={f'ADD{i}':v for i,v in enumerate(items)},mutation={'items':len(items)})
def prop(c,p):return B('component_set_get',{'COMPONENT_SELECTOR':c,'PROP':p},mutation={'component_type':types[c],'instance_name':c,'property_name':p,'set_or_get':'get','is_generic':'false'})
def put(c,p,v):return B('component_set_get',{'COMPONENT_SELECTOR':c,'PROP':p},{'VALUE':v},mutation={'component_type':types[c],'instance_name':c,'property_name':p,'set_or_get':'set','is_generic':'false'})
def method(c,m,*vs):return B('component_method',{'COMPONENT_SELECTOR':c},values={f'ARG{i}':v for i,v in enumerate(vs)},mutation={'component_type':types[c],'instance_name':c,'method_name':m,'is_generic':'false'})
def eq(a,b):return B('logic_compare',{'OP':'EQ'},{'A':a,'B':b})
def cmp(op,a,b):return B('math_compare',{'OP':op},{'A':a,'B':b})
def neg(v):return B('logic_negate',values={'BOOL':v})
def either(a,b):return B('logic_operation',{'OP':'OR'},{'A':a,'B':b},mutation={'items':2})
def both(a,b):return B('logic_operation',{'OP':'AND'},{'A':a,'B':b},mutation={'items':2})
def calc(typ,a,b):
 if typ in ['math_add','math_multiply']:return B(typ,values={'NUM0':a,'NUM1':b},mutation={'items':2})
 return B(typ,values={'A':a,'B':b})
def choose(test,yes,no=None):return B('controls_if',values={'IF0':test},stmts={'DO0':yes,'ELSE':no},mutation={'elseif':0,'else':1 if no is not None else 0})
def foreach(var,items,body):return B('controls_forEach',{'VAR':var},{'LIST':items},{'DO':body})
def at(items,n):return B('lists_select_item',values={'LIST':items,'NUM':num(n)})
def add(items,item):return B('lists_add_items',values={'LIST':items,'ITEM0':item},mutation={'items':1})
def length(items):return B('lists_length',values={'LIST':items})
def trim(v):return B('text_trim',values={'TEXT':v})
def isempty(v):return eq(trim(v),txt(''))
def fmt(v):return B('math_format_as_decimal',values={'NUM':v,'PLACES':num(2)})
def validnum(v):return B('math_is_a_number',{'OP':'NUMBER'},{'NUM':v})
def call(name,*args):
 m=E.Element('mutation',name=name)
 for i in range(len(args)):E.SubElement(m,'arg',name='arg'+str(i))
 return B('procedures_callnoreturn',{'PROCNAME':name},{f'ARG{i}':v for i,v in enumerate(args)},mutation=m)
def proc(name,args,body):
 m=E.Element('mutation')
 for a in args:E.SubElement(m,'arg',name=a)
 return B('procedures_defnoreturn',{'NAME':name},stmts={'STACK':body},mutation=m)
def event(c,e,body):return B('component_event',{'COMPONENT_SELECTOR':c},stmts={'DO':body},mutation={'component_type':types[c],'instance_name':c,'event_name':e,'is_generic':'false'})
def alert(v):return method('Notice','ShowAlert',v)
def nowdate():return method('Clock1','FormatDateTime',method('Clock1','Now'),txt('yyyy-MM-dd'))
blocks=[]
for name,value in [('vehicles',lst()),('records',lst()),('filtered',lst()),('rows',lst()),('selected',txt('')),('date',txt('')),('location',txt('')),('photo',txt('')),('photoFilename',txt('')),('recordIndex',num(0)),('pendingDelete',num(0)),('maintenanceTotal',num(0)),('partsTotal',num(0)),('chartScale',num(1))]:blocks.append(B('global_declaration',{'NAME':name},{'VALUE':value}))
blocks.append(proc('Persist',[],chain(method('Storage','StoreValue',txt('vehicles'),glob('vehicles')),method('Storage','StoreValue',txt('records'),glob('records')),method('Storage','StoreValue',txt('selected'),glob('selected')))))
blocks.append(proc('StopLocation',[],chain(put('Location1','Enabled',boolean(False)),put('Clock1','TimerEnabled',boolean(False)))))
blocks.append(proc('SwitchView',['view'],chain(call('StopLocation'),put('GaragePanel','Visible',eq(get('view'),txt('garage'))),put('RecordPanel','Visible',eq(get('view'),txt('record'))),put('HistoryPanel','Visible',eq(get('view'),txt('history'))))))
blocks.append(proc('ClearForm',[],chain(call('StopLocation'),setg('date',nowdate()),put('DateLabel','Text',glob('date')),put('MileageInput','Text',txt('')),put('DescriptionInput','Text',txt('')),put('CostInput','Text',txt('')),put('NotesInput','Text',txt('')),setg('location',txt('')),setg('photo',txt('')),setg('photoFilename',txt('')),put('RecordImage','Picture',txt('car.png')),put('LocationLabel','Text',txt('No location attached.')))))
# Two bars share a scale, and never divide by zero.
blocks.append(proc('DrawChart',[],chain(method('SpendingCanvas','Clear'),setg('chartScale',num(1)),choose(cmp('GT',glob('maintenanceTotal'),glob('chartScale')),setg('chartScale',glob('maintenanceTotal'))),choose(cmp('GT',glob('partsTotal'),glob('chartScale')),setg('chartScale',glob('partsTotal'))),put('SpendingCanvas','PaintColor',num(-14648720)),method('SpendingCanvas','DrawText',txt('Maintenance'),num(12),num(24)),method('SpendingCanvas','DrawLine',num(12),num(50),calc('math_add',num(12),calc('math_multiply',calc('math_division',glob('maintenanceTotal'),glob('chartScale')),calc('math_subtract',prop('SpendingCanvas','Width'),num(32)))),num(50)),put('SpendingCanvas','PaintColor',num(-4683776)),method('SpendingCanvas','DrawText',txt('Parts'),num(12),num(100)),method('SpendingCanvas','DrawLine',num(12),num(126),calc('math_add',num(12),calc('math_multiply',calc('math_division',glob('partsTotal'),glob('chartScale')),calc('math_subtract',prop('SpendingCanvas','Width'),num(32)))),num(126)))))
# Filter copies keep history selection independent of the full record list.
blocks.append(proc('Refresh',[],chain(
 put('VehiclePicker','Elements',glob('vehicles')),put('VehiclePicker','Text',glob('selected')),choose(eq(glob('selected'),txt('')),put('VehiclePicker','Text',txt('Choose a vehicle'))),
 put('RecordVehicleLabel','Text',join(txt('Vehicle: '),glob('selected'))),put('HistoryVehicleLabel','Text',join(txt('Vehicle: '),glob('selected'))),
 setg('filtered',lst()),setg('rows',lst()),setg('recordIndex',num(0)),setg('maintenanceTotal',num(0)),setg('partsTotal',num(0)),
 foreach('entry',glob('records'),choose(eq(at(get('entry'),2),glob('selected')),chain(add(glob('filtered'),get('entry')),add(glob('rows'),join(at(get('entry'),4),txt('  '),at(get('entry'),3),txt('  $'),fmt(at(get('entry'),7)),txt('\n'),at(get('entry'),6))),choose(eq(at(get('entry'),3),txt('Maintenance')),setg('maintenanceTotal',calc('math_add',glob('maintenanceTotal'),at(get('entry'),7))),setg('partsTotal',calc('math_add',glob('partsTotal'),at(get('entry'),7))))))),
 put('RecordsList','Elements',glob('rows')),put('DetailLabel','Text',txt('Tap a record to read its details.')),put('DetailImage','Picture',txt('car.png')),put('DeleteRecordButton','Enabled',boolean(False)),
 put('SummaryLabel','Text',join(glob('selected'),txt('\nRecords: '),length(glob('filtered')),txt('\nMaintenance: $'),fmt(glob('maintenanceTotal')),txt('    Parts: $'),fmt(glob('partsTotal')))),call('DrawChart'))))
blocks.append(event('Screen1','Initialize',chain(setg('vehicles',method('Storage','GetValue',txt('vehicles'),lst())),setg('records',method('Storage','GetValue',txt('records'),lst())),setg('selected',method('Storage','GetValue',txt('selected'),txt(''))),call('ClearForm'),call('Refresh'),call('SwitchView',txt('garage')))))
blocks.append(event('GarageButton','Click',chain(call('Refresh'),call('SwitchView',txt('garage')))))
blocks.append(event('HistoryButton','Click',chain(call('Refresh'),call('SwitchView',txt('history')))))
blocks.append(event('NewButton','Click',choose(eq(glob('selected'),txt('')),alert(txt('Add and choose a vehicle in Garage first.')),chain(call('ClearForm'),call('SwitchView',txt('record'))))))
blocks.append(event('AddVehicleButton','Click',choose(isempty(prop('VehicleInput','Text')),alert(txt('Enter a vehicle name, including its year, make, and model.')),choose(B('lists_is_in',values={'ITEM':trim(prop('VehicleInput','Text')),'LIST':glob('vehicles')}),alert(txt('That vehicle already exists. Choose it from the list.')),chain(add(glob('vehicles'),trim(prop('VehicleInput','Text'))),setg('selected',trim(prop('VehicleInput','Text'))),put('VehicleInput','Text',txt('')),call('Persist'),call('Refresh'),put('StatusLabel','Text',txt('Vehicle added. Select Add record to begin.')))))))
blocks.append(event('VehiclePicker','AfterPicking',chain(setg('selected',prop('VehiclePicker','Selection')),call('Persist'),call('Refresh'))))
blocks.append(event('ServiceDate','AfterDateSet',chain(setg('date',method('Clock1','FormatDateTime',prop('ServiceDate','Instant'),txt('yyyy-MM-dd'))),put('DateLabel','Text',glob('date')))))
# Record schema: id, vehicle, kind, date, mileage, description, cost, notes, location, image.
save=chain(add(glob('records'),lst(method('Clock1','SystemTime'),glob('selected'),prop('TypeSpinner','Selection'),glob('date'),calc('math_add',num(0),prop('MileageInput','Text')),trim(prop('DescriptionInput','Text')),calc('math_add',num(0),prop('CostInput','Text')),trim(prop('NotesInput','Text')),glob('location'),glob('photo'))),call('Persist'),choose(prop('SoundSwitch','Checked'),method('SaveSound','Play')),call('ClearForm'),call('Refresh'),call('SwitchView',txt('history')),put('StatusLabel','Text',txt('Record saved on this phone.')))
# Nested validation guards numeric coercion so invalid text never reaches arithmetic.
validation=choose(eq(glob('selected'),txt('')),alert(txt('Select a vehicle first.')),choose(isempty(prop('DescriptionInput','Text')),alert(txt('Enter a description or part name.')),choose(neg(both(validnum(prop('MileageInput','Text')),validnum(prop('CostInput','Text')))),alert(txt('Mileage and cost must be decimal numbers. Use 0 for a free item.')),choose(either(cmp('LT',prop('MileageInput','Text'),num(0)),cmp('LT',prop('CostInput','Text'),num(0))),alert(txt('Mileage and cost cannot be negative.')),choose(neg(eq(B('math_round',values={'NUM':prop('MileageInput','Text')}),calc('math_add',num(0),prop('MileageInput','Text')))),alert(txt('Mileage must be a whole number of miles.')),save)))))
blocks.append(event('SaveRecordButton','Click',validation))
blocks.append(event('CancelRecordButton','Click',chain(call('ClearForm'),call('SwitchView',txt('garage')))))
blocks.append(event('CaptureLocationButton','Click',chain(setg('location',txt('')),put('LocationLabel','Text',txt('Waiting for location (up to 20 seconds)...')),put('Location1','Enabled',boolean(True)),put('Clock1','TimerEnabled',boolean(True)))))
blocks.append(event('Location1','LocationChanged',chain(setg('location',join(get('latitude'),txt(', '),get('longitude'))),put('LocationLabel','Text',join(txt('Attached coordinates: '),glob('location'))),call('StopLocation'))))
blocks.append(event('Clock1','Timer',chain(call('StopLocation'),put('LocationLabel','Text',txt('No location received. Turn on device location and try again, or save without it.')))))
blocks.append(event('Screen1','PermissionDenied',chain(call('StopLocation'),put('LocationLabel','Text',txt('Permission denied. You can still save a record without an attachment.')),alert(join(txt('Permission denied: '),get('permissionName'))))))
def scope(v):return B('helpers_dropdown',{'OPTION':v},mutation={'key':'FileScope'})
def replace(text,segment,replacement):return B('text_replace_all',values={'TEXT':text,'SEGMENT':segment,'REPLACEMENT':replacement})
blocks.append(event('PhotoPicker','AfterPicking',chain(setg('photoFilename',join(txt('photos/'),method('Clock1','SystemTime'),txt('.jpg'))),choose(method('ImageFiles','CopyFile',scope('Shared'),replace(join(txt('file://'),prop('PhotoPicker','Selection')),method('ImageFiles','MakeFullPath',scope('Shared'),txt('')),txt('')),scope('Private'),glob('photoFilename')),chain(setg('photo',method('ImageFiles','MakeFullPath',scope('Private'),glob('photoFilename'))),put('RecordImage','Picture',glob('photo'))),alert(txt('Could not save the image. Try another image or save without it.'))))))
blocks.append(event('ClearAttachmentsButton','Click',chain(call('StopLocation'),setg('photo',txt('')),setg('photoFilename',txt('')),setg('location',txt('')),put('RecordImage','Picture',txt('car.png')),put('LocationLabel','Text',txt('No location attached.')))))
# History detail selected by index into the filtered view.
blocks.append(proc('ShowDetail',['entry'],chain(put('DetailLabel','Text',join(at(get('entry'),4),txt(' / '),at(get('entry'),3),txt('\nMileage: '),at(get('entry'),5),txt(' mi\nDescription: '),at(get('entry'),6),txt('\nCost: $'),fmt(at(get('entry'),7)),txt('\nNotes: '),at(get('entry'),8),txt('\nLocation: '),at(get('entry'),9))),choose(eq(at(get('entry'),10),txt('')),put('DetailImage','Picture',txt('car.png')),put('DetailImage','Picture',at(get('entry'),10))),put('DeleteRecordButton','Enabled',boolean(True)))))
blocks.append(event('RecordsList','AfterPicking',choose(cmp('GT',prop('RecordsList','SelectionIndex'),num(0)),chain(setg('recordIndex',prop('RecordsList','SelectionIndex')),call('ShowDetail',B('lists_select_item',values={'LIST':glob('filtered'),'NUM':glob('recordIndex')}))))))
blocks.append(event('DeleteRecordButton','Click',choose(cmp('GT',glob('recordIndex'),num(0)),chain(setg('pendingDelete',at(B('lists_select_item',values={'LIST':glob('filtered'),'NUM':glob('recordIndex')}),1)),method('Notice','ShowChooseDialog',txt('Delete this record permanently?'),txt('Confirm deletion'),txt('Delete'),txt('Cancel'),boolean(False))))))
# Build a retained list rather than mutate a list while iterating through it.
blocks.append(event('Notice','AfterChoosing',choose(eq(get('choice'),txt('Delete')),chain(setg('rows',lst()),foreach('entry',glob('records'),choose(neg(eq(at(get('entry'),1),glob('pendingDelete'))),add(glob('rows'),get('entry')))),setg('records',glob('rows')),setg('pendingDelete',num(0)),call('Persist'),call('Refresh'),put('StatusLabel','Text',txt('Record deleted.'))))))
blocks.append(event('AboutButton','Click',method('Notice','ShowMessageDialog',txt('Project Car Maintenance 1.0.1\nAlexander Carvajal / COM-437\n\nAdd a vehicle, save records, then tap a history row for details. Costs use USD.\n\nAll records stay on this device. Location capture is optional and stops after a fix or 20 seconds. Image attachments are copied to private app storage. Uninstalling the app clears its data. There is no cloud backup.\n\nParts notes do not certify compatibility. Verify fitment before installation.'),txt('Help and privacy'),txt('OK'))))
blocks.append(event('ChartClock','Timer',chain(put('ChartClock','TimerEnabled',boolean(False)),call('DrawChart'))))
blocks.append(event('Screen1','BackPressed',choose(prop('GaragePanel','Visible'),chain(call('StopLocation'),B('controls_closeApplication')),chain(call('StopLocation'),call('SwitchView',txt('garage'))))))
blocks.append(event('Screen1','ErrorOccurred',chain(call('StopLocation'),alert(join(txt('Unable to complete this action: '),get('message'))))))
xml=E.Element('xml',xmlns='http://www.w3.org/1999/xhtml')
for i,b in enumerate(blocks):b.set('x',str(40+(i//10)*1800));b.set('y',str(40+(i%10)*700));xml.append(b)
E.SubElement(xml,'yacodeblocks',ya_version='240',language_version='41')
E.indent(xml);E.ElementTree(xml).write(PKG/'Screen1.bky',encoding='utf-8',xml_declaration=False)
(BASE/'tools/component-map.json').write_text(json.dumps(types,indent=2))
print(f'Generated Designer: {len(types)} components; Blocks: {len(blocks)} top-level stacks, {len(list(xml.iter("block")))} blocks.')
