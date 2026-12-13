/** Validate editable blocks and emit YAIL using MIT's actual generator. */
import fs from 'node:fs';import path from 'node:path';import {createRequire} from 'node:module';
const require=createRequire(process.env.PCM_NODE_MODULES ? path.join(process.env.PCM_NODE_MODULES,'package.json') : import.meta.url);const {chromium}=require('playwright');
const base=path.resolve(import.meta.dirname,'..'),root=path.join(base,'appinventor/src/appinventor/ai_Mitsu3K/ProjectCarMaintenance');
const scm=JSON.parse(fs.readFileSync(path.join(root,'Screen1.scm'),'utf8').split('$JSON')[1].split('|#')[0]);const xml=fs.readFileSync(path.join(root,'Screen1.bky'),'utf8');
const b=await chromium.launch({executablePath:process.env.PCM_CHROME || chromium.executablePath(),headless:true,args:['--no-sandbox','--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1400,height:1000}});
let errors=[];p.on('pageerror',e=>{if(!e.message.includes('Failed to fetch')) errors.push(e.message)});p.on('console',m=>{if(m.type()==='warning')console.log('EDITOR:',m.text())});
await p.goto('file://'+path.resolve(base,'tools/editor.html'));
try{
const result=await p.evaluate(({scm,xml})=>{
 const w=Blockly.BlocklyEditor.create(document.getElementById('blocklyDiv'),'1_Screen1',false,false,false);Blockly.common.setMainWorkspace(w);w.populateComponentTypes(JSON.stringify(componentTypeJson),{});window.w=w;
 function reg(c){w.addComponent(c.Uuid,c.$Name,c.$Type);(c.$Components||[]).forEach(reg)}reg(scm.Properties);
 Blockly.Events.disable();Blockly.Xml.domToWorkspace(Blockly.utils.xml.textToDom(xml),w);w.loadCompleted=true;
 const loose=w.getTopBlocks(false).filter(x=>!['component_event','procedures_defnoreturn','procedures_defreturn','global_declaration'].includes(x.type)).map(x=>({type:x.type,id:x.id}));
 const empty=[];for(const x of w.getAllBlocks(false)){for(const i of x.inputList){if(i.connection && !i.connection.targetBlock() && i.type===Blockly.inputs.inputTypes.VALUE)empty.push({id:x.id,type:x.type,input:i.name})}}
 const yail=AI.Yail.getFormYail(JSON.stringify(scm),'appinventor.ai_Mitsu3K.ProjectCarMaintenance.Screen1',false,w);
 return {blocks:w.getAllBlocks(false).length,top:w.getTopBlocks(false).length,loose,empty,yail,roundtrip:Blockly.Xml.domToPrettyText(Blockly.Xml.workspaceToDom(w)),warnings:w.getAllBlocks(false).filter(x=>x.isBadBlock && x.isBadBlock()).map(x=>x.id)};
},{scm,xml});
if(result.loose.length||result.empty.length)throw new Error(JSON.stringify({loose:result.loose,empty:result.empty}));
fs.writeFileSync(path.join(root,'Screen1.yail'),result.yail);fs.writeFileSync(path.join(base,'tools/block-validation.json'),JSON.stringify({...result,yail:undefined,roundtrip:undefined,editorErrors:errors},null,2));
console.log(JSON.stringify({blocks:result.blocks,top:result.top,loose:result.loose,empty:result.empty,yailBytes:result.yail.length,editorErrors:errors}));
await p.evaluate(()=>{w.getTopBlocks(false).forEach(x=>x.setCollapsed(true));w.zoomToFit()});await p.screenshot({path:path.join(base,'docs/blocks-overview.png'),fullPage:true});
}finally{await b.close()}
