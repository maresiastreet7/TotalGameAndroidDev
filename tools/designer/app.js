const $ = id => document.getElementById(id)
const paths = {
  wand:'m3 18 12-12 3 3-12 12-3-3ZM12 9l3 3M5 3v5M2.5 5.5h5M19 14v6m-3-3h6M20 2v3m-1.5-1.5h3',
  folder:'M3 19V5a1 1 0 0 1 1-1h6l2 3h8a1 1 0 0 1 1 1v11H3Z',
  book:'M12 6C8 3 4 4 2 4v15c4-1 7-1 10 1 3-2 6-2 10-1V4c-4-1-7 0-10 2v14',
  help:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0ZM9.5 9a2.5 2.5 0 1 1 4.2 1.8C12 12 12 12.5 12 13.5M12 17v.2',
  globe:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0ZM2 12h20M12 2c-6 6-6 14 0 20 6-6 6-14 0-20Z',
  upload:'M4 15v5h16v-5M12 15V3m-5 5 5-5 5 5',
  play:'M6 4v16l13-8Z',check:'m5 12 4 4L19 6',
  sliders:'M3 7h3m5 0h10M3 17h10m5 0h3M6 7a2.5 2.5 0 1 1 5 0 2.5 2.5 0 1 1-5 0ZM13 17a2.5 2.5 0 1 1 5 0 2.5 2.5 0 1 1-5 0Z',
  download:'M4 15v5h16v-5M12 3v12m-5-5 5 5 5-5',
  layers:'m2 8 10-5 10 5-10 5ZM2 12l10 5 10-5M2 16l10 5 10-5',
  burst:'M12 2v20M2 12h20M7 3l10 18M3 7l18 10M17 3 7 21M21 7 3 17',
  term:'M4 4h16a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1ZM7 9l3 3-3 3m6 0h4',
  refresh:'M3 11a9 9 0 1 1 2 7M3 4v7h7',
  expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',
  touch:'M9 13V5a2 2 0 0 1 4 0v7l6 1a2 2 0 0 1 2 2l-2 7H9l-5-7a2 2 0 0 1 3-2l2 2M5 7a6 6 0 1 1 12 0',
  plus:'M4 12h16M12 4v16',x:'M5 5l14 14M19 5 5 19'
}
document.querySelectorAll('[data-icon]').forEach(icon=>{
  icon.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+paths[icon.dataset.icon]+'"/></svg>'
})

const labels = {
  cancel:['Cancelar generación','Cancel generation'],cancelled:['Generación cancelada','Generation cancelled'],
  create:['Crear','Create'], history:['Mis proyectos','My projects'], library:['Catálogo','Catalog'], guide:['Guía','Guide'],
  title:['Nuevo proyecto','New project'], import:['Importar JSON','Import JSON'], test:['Probar','Play'],
  starter:['Elige una plantilla','Pick a starter'], reflex:['Reflejos','Reflexes'], memory:['Memoria','Memory'], counter:['Contador','Counter'],
  details:['Define tu idea','Describe your idea'], name:['Nombre','Project name'], package:['Identificador de Android','Android package ID'],
  goal:['¿Qué quieres crear?','What do you want to build?'], customize:['Ajustar cuestionario','Customize brief'],
  generation:['Configura la generación','Generation settings'], none:['Sin IA','No AI'], source:['Código ZIP','Source ZIP'],
  preview:['Demo interactiva','Interactive demo'], hint:['Prueba la plantilla base antes de crear tu proyecto.','Play the starter before creating your project.'],
  restart:['Reiniciar demo','Reset demo'], expand:['Ampliar o reducir','Expand or collapse'],
  generate:['Preparando el proyecto','Preparing project'], implement:['Implementando tu idea','Implementing your idea'],
  repair:['Revisando el fallo de Gradle','Reviewing Gradle failure'], build:['Ejecutando pruebas y compilación','Running tests and build'],
  export:['Empaquetando archivos','Packaging files'], done:['Proyecto listo','Project ready'], failed:['Se ha detenido el proceso','Process stopped'],
  running:['En curso','Running'], logs:['Registro de ejecución','Execution log'],
  start:['Crear proyecto','Create project'], offline:['Descargar encargo','Download brief'],
  base:['Se aplica el nombre y el identificador. Tu idea queda en el plan para implementarla después.',
        'Applies the name and package. Your idea goes into the plan for later implementation.'],
  local:['La demo guarda un encargo JSON. Inicia el diseñador local para crear el proyecto Android.',
         'This demo saves a JSON brief. Start the local designer to generate the Android project.'],
  optional:['Las respuestas en blanco se guardan como supuestos en PLAN.md. Evita claves y datos personales.',
            'Blank answers become assumptions in PLAN.md. Keep keys and personal information out.'],
  confirm:['Aplicar','Apply'], install:['Cómo empezar','Getting started'], empty:['Tus proyectos aparecerán aquí.','Your projects will appear here.'],
  unavailable:['No se encontró el ejecutable. Instálalo, inicia sesión y reinicia el diseñador.',
               'Executable unavailable. Install it, sign in and restart the designer.'],
  warn:['El agente recibirá el encargo y archivos del proyecto. Puede consumir cuota. Usa solo instrucciones de confianza.',
        'The agent receives the brief and project files. Usage may incur charges. Use only trusted instructions.'],
  invalid:['Revisa el JSON, el nombre, el objetivo y el identificador.','Check JSON, name, goal and package ID.'],
  check:['Comprueba el resultado en Android Studio. La demo del navegador representa la plantilla inicial.',
         'Check the result in Android Studio. The browser demo represents the initial starter.'],
  wait:['Puedes cerrar este panel y consultar el avance en Mis proyectos. Deja abierta la terminal del servidor.',
        'Close this panel and check progress under My projects. Leave the server terminal open.'],
  err:['Consulta el registro y revisa el entorno en la guía. Se conserva la carpeta de trabajo.',
       'Check the log and review setup in the guide. The working folder is preserved.'],
  missing:['Para compilar instala los requisitos que faltan y reinicia el diseñador.','Install the missing build tools and restart the designer to compile.'],
  ai:['Ejecuta la sesión local del agente en una carpeta nueva.','Runs the local agent session in a new directory.']
}
const templates = {
  game:['Lumen Relay','dev.totalgame.lumen',
    'Crea un juego de reflejos. El jugador tiene 20 segundos para tocar el rombo iluminado tantas veces como pueda.',
    'Build a reflex game. Give the player 20 seconds to tap the glowing diamond as many times as possible.'],
  memory:['Echo Tiles','dev.totalgame.echo',
    'Crea un juego de memoria con cuatro casillas numeradas. Cada acierto alarga la secuencia y un fallo acaba la partida.',
    'Make a memory game with four numbered tiles. Extend the sequence after each success and end the game on a mistake.'],
  app:['Pocket Tally','dev.totalgame.tally',
    'Quiero contar tareas terminadas, deshacer un toque accidental y guardar el total en el dispositivo.',
    'Count completed tasks, undo accidental taps and keep the total on the device.']
}
const online = Boolean(studio.token)
const ready = online && Object.values(studio.config.requirements).every(Boolean)
let lang='es', current='game', provider='none', dispose, timerID, lastJob
const drafts={}
const t=key=>labels[key][lang==='es'?0:1]
const tr=(es,en)=>lang==='es'?es:en
const kind=()=> current==='app'?'app':'game'
const prompts=()=>studio.questions.filter(q=>q.key!=='goal'&&(!q.type||q.type===kind()))
const data=()=>drafts[current]
const initialGoal=()=>templates[current][lang==='es'?2:3]
function node(tag,text='',cls=''){
  const el=document.createElement(tag)
  el.textContent=text
  el.className=cls
  return el
}
function error(message=''){
  $('error').hidden=!message
  $('error').textContent=message
  if(message)$('error').scrollIntoView({block:'nearest'})
}
function dialog(title){
  clearTimeout(timerID)
  $('modalTitle').textContent=title
  $('body').replaceChildren()
  if(!$('modal').open)$('modal').showModal()
  $('modal').scrollTop=0
  return $('body')
}
$('modal').onclose=()=>{clearTimeout(timerID);lastJob=null}
$('close').onclick=()=>$('modal').close()
function demo(){
  if(dispose)dispose()
  dispose=mountGame($('game'),current,lang)
}
function select(preset){
  current=preset
  const [name,id]=templates[current]
  drafts[current]??={name,package:id}
  $('name').value=data().name
  $('package').value=data().package
  $('goal').value=data().goal??initialGoal()
  document.querySelectorAll('[data-preset]').forEach(btn=>btn.setAttribute('aria-pressed',String(btn.dataset.preset===current)))
  $('answers').textContent=prompts().filter(q=>data()[q.key]).length||''
  error()
  demo()
}
function choose(next){
  provider=next
  document.querySelectorAll('[data-provider]').forEach(btn=>btn.setAttribute('aria-pressed',String(btn.dataset.provider===next)))
  const installed=next==='none'||online&&studio.config.providers[next]
  $('providerNote').textContent=!online?t('local'):!installed?t('unavailable'):next==='none'?t('base'):t('warn')
  $('submit').disabled=online&&!installed
  $('submit').querySelector('span').textContent=t(online?'start':'offline')
  $('target').hidden=!online
  $('target').title=ready?'':t('missing')
  if(online&&!ready&&installed)$('providerNote').textContent+=' '+t('missing')
  for(const opt of $('target').options)opt.disabled=!ready&&opt.value!=='source'
  $('target').setAttribute('aria-label',tr('Archivos de salida','Output files'))
  $('providers').hidden=!online
  $('submit').style.gridColumn=online?'':'1 / -1'
}
function translate(){
  document.documentElement.lang=lang
  document.querySelectorAll('[data-i]').forEach(el=>el.textContent=t(el.dataset.i))
  for(const id of ['help','import','restart','expand']){
    const label=t(id==='help'?'guide':id)
    $(id).title=label
    $(id).setAttribute('aria-label',label)
  }
  $('language').querySelector('span').textContent=tr('EN','ES')
  $('language').setAttribute('aria-label',tr('English','Español'))
  $('library').href=online?'/catalog':'https://github.com/maresiastreet7/TotalGameAndroidDev/blob/main/docs/'+lang+'/catalog.md'
  $('historyTab').hidden=!online

  select(current)
  choose(provider)
  if(!$('history').hidden)historyPage()
}
$('language').onclick=()=>{lang=tr('en','es');translate()}
document.querySelectorAll('[data-preset]').forEach(btn=>btn.onclick=()=>select(btn.dataset.preset))
document.querySelectorAll('[data-provider]').forEach(btn=>btn.onclick=()=>choose(btn.dataset.provider))
for(const id of ['name','package','goal'])$(id).oninput=()=>{data()[id]=$(id).value;error()}
$('restart').onclick=demo
$('expand').onclick=()=>$('preview').classList.toggle('big')
document.addEventListener('keydown',e=>{if(e.key==='Escape')$('preview').classList.remove('big')})
$('previewJump').onclick=()=>$('preview').scrollIntoView({block:'center'})
$('questions').onclick=()=>{
  const body=dialog(t('customize'))
  body.append(node('p',t('optional'),'muted'))
  const fields=[]
  for(const q of prompts()){
    const [label,defaultValue]=q[lang]
    const wrapper=node('label',label)
    const field=node('textarea')
    field.value=data()[q.key]||''
    field.rows=2
    field.maxLength=4000
    field.placeholder=current==='memory'&&['progress','loop'].includes(q.key)?initialGoal():defaultValue
    wrapper.append(field)
    body.append(wrapper)
    fields.push([q.key,field])
  }
  const apply=node('button',t('confirm'),'primary')
  apply.onclick=()=>{
    for(const [key,field] of fields){
      if(field.value.trim())data()[key]=field.value.trim()
      else delete data()[key]
    }
    $('answers').textContent=fields.filter(([k])=>data()[k]).length||''
    $('modal').close()
  }
  body.append(apply)
}
function brief(){
  if(!$('builder').reportValidity())return
  const b={...data(),type:kind(),lang,name:$('name').value.trim(),package:$('package').value,goal:$('goal').value.trim()}
  if(current==='memory')b.preset='memory'
  if(!b.goal||!/^[\p{L}\p{N}][\p{L}\p{N}_ .&'’+()!-]*$/u.test(b.name)){error(t('invalid'));return}
  return b
}
function download(){
  const b=brief()
  if(!b)return
  const a=node('a')
  a.href=URL.createObjectURL(new Blob([JSON.stringify(b,null,2)],{type:'application/json'}))
  a.download='brief.json'
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),2000)
}
$('save').onclick=download
$('import').onclick=()=>$('upload').click()
$('upload').onchange=async()=>{
  const file=$('upload').files[0]
  if(!file)return
  try{
    if(file.size>300000)throw Error()
    const b=JSON.parse(await file.text())
    const preset=b.preset||b.type
    const keys=['name','package','lang','type','preset',...studio.questions.filter(q=>!q.type||q.type===b.type).map(q=>q.key)]
    if(!['es','en'].includes(b.lang)||!['game','app','memory'].includes(preset)||
       b.type!==(preset==='app'?'app':'game')||!b.name||!b.package||!b.goal||
       Object.entries(b).some(([k,v])=>!keys.includes(k)||typeof v!=='string'||v.length>4000))throw Error()
    lang=b.lang
    current=preset
    delete b.preset
    drafts[current]=b
    translate()
    brief()
  }catch{error(t('invalid'))}
  finally{$('upload').value=''}
}
const github='https://github.com/maresiastreet7/TotalGameAndroidDev'
$('help').onclick=()=>{
  const body=dialog(t('install'))
  const link=node('a',tr('Descargar la última versión','Download latest version'),'download')
  link.href=github+'/releases/latest'
  link.target='_blank'
  link.rel='noopener'
  const tutorial=node('a',tr('Tutoriales paso a paso','Step-by-step tutorials'))
  tutorial.href=github+'/blob/main/docs/'+lang+'/tutorials.md'
  tutorial.target='_blank'
  tutorial.rel='noopener'
  body.append(node('p',tr('Descarga y extrae el ZIP de TotalGameAndroidDev. Con Python 3.10 o superior abre una terminal en esa carpeta y ejecuta el comando. En Windows usa py -3.',
                        'Download and extract the TotalGameAndroidDev ZIP. With Python 3.10 or later, open a terminal there and run the command. On Windows use py -3.')),
              link,node('pre','python3 tg.py designer'),
              node('p',tr('Abre la dirección de la terminal. Importa tu brief.json o elige una plantilla. Sin IA se genera el código de la plantilla y tu plan. Para implementar cambios elige un agente instalado y autenticado.',
                           'Open the address in the terminal. Import your brief.json or pick a starter. Without AI you get starter code and your plan. To implement changes, select an installed, signed-in agent.')),
              node('pre','claude auth status\ncodex login status'),
              node('p',tr('Para generar un APK o AAB necesitas JDK 21, SDK 36 y Build Tools 35.0.0. Gradle ejecuta código local. Usa solo proyectos de confianza.',
                           'Building an APK or AAB requires JDK 21, SDK 36 and Build Tools 35.0.0. Gradle executes local code. Only use trusted projects.')))
  if(online){
    body.append(node('h3',tr('Entorno local','Local environment')))
    for(const [name,ok] of Object.entries({...studio.config.requirements,...studio.config.providers}))
      body.append(node('p',(ok?'✓ ':'– ')+name+(ok?'':tr(' · No detectado',' · Not found')),ok?'good':'muted'))
    if(!ready)body.append(node('p',t('missing')))
  }
  body.append(tutorial)
}
async function request(path,body){
  const res=await fetch('/api/jobs'+path,{method:body?'POST':'GET',headers:{'X-TG-Token':studio.token,'Content-Type':'application/json'},body:body&&JSON.stringify(body)})
  const result=await res.json()
  if(!res.ok)throw Error(result.error||tr('Error del servidor. Recarga la página.','Server error. Reload the page.'))
  return result
}
async function showJob(key){
  lastJob=key
  const body=dialog(t('running'))
  const line=node('strong'), progress=node('progress'), msg=node('p','','muted'), links=node('div','','links')
  const details=node('details'), log=node('pre','','log')
  details.append(node('summary',t('logs')),log)
  const directory=node('pre')
  const stop=node('button',t('cancel'),'bad')
  stop.hidden=true
  stop.onclick=async()=>{
    stop.disabled=true
    try{await request('/'+key+'/cancel',{})}catch{stop.disabled=false}
  }
  body.append(line,progress,msg,links,stop,details,directory)
  async function poll(){
    try{
      const job=await request('/'+key)
      if(!$('modal').open||lastJob!==key)return
      $('modalTitle').textContent=job.name
      const pending=job.state==='running'
      stop.hidden=!pending
      directory.textContent=job.location||'out/designer/'+key+'/project'
      line.textContent=t(pending?job.stage:job.state)
      progress.hidden=!pending
      msg.textContent=t(pending?'wait':job.state==='done'?'check':'err')
      log.textContent=job.log
      log.scrollTop=log.scrollHeight
      if(pending){timerID=setTimeout(poll,1200);return}
      if(job.state!=='done'){details.open=true;line.className='bad'}
      else line.className='good'
      for(const file of job.files){
        const link=node('a',file,'download')
        link.href='/download/'+key+'/'+file
        link.download=file
        links.append(link)
      }
      if(!$('history').hidden)historyPage()
    }catch(e){line.textContent=e.message;line.className='bad';progress.hidden=true}
  }
  poll()
}
async function historyPage(){
  showEditor(false)
  const list=$('list')
  list.replaceChildren()
  try{
    const jobs=await request('')
    if(!jobs.length)list.append(node('p',t('empty'),'muted'))
    for(const job of jobs){
      const row=node('button','','row')
      const meta=node('div')
      meta.append(node('b',job.name),node('small',new Date(job.created*1000).toLocaleString(lang)+' · '+templates[job.preset][0]+' · '+(job.provider==='none'?t('none'):job.provider)))
      row.append(meta,node('span',t(job.state),job.state==='failed'?'bad':'good'))
      row.onclick=()=>showJob(job.id)
      list.append(row)
    }
  }catch(e){list.append(node('p',e.message,'bad'))}
}
function showEditor(visible){
  $('history').hidden=visible
  $('editor').hidden=!visible
  $('createTab').classList.toggle('selected',visible)
  $('historyTab').classList.toggle('selected',!visible)
}
$('historyTab').onclick=historyPage
$('createTab').onclick=$('back').onclick=()=>showEditor(true)
$('builder').onsubmit=async event=>{
  event.preventDefault()
  if(!online){download();return}
  const b=brief()
  if(!b)return
  $('submit').disabled=true
  error()
  try{
    const job=await request('',{brief:b,provider,target:$('target').value})
    showJob(job.id)
  }catch(e){error(e.message)}
  finally{$('submit').disabled=false}
}
$('target').value=ready?'apk':'source'
translate()
