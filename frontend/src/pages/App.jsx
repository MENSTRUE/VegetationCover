import React, {useEffect,useRef,useState} from 'react'
import {Activity,ArrowDownToLine,CheckCircle2,CloudUpload,FileImage,Layers,Leaf,RefreshCcw,ShieldCheck,TriangleAlert, X} from 'lucide-react'
import {getHealth,getModel,analyzeImage} from '../services/api'
const LABELS = {background:'Background',building:'Building',woodland:'Woodland',water:'Water',road:'Road'}
const COLORS = ['#111827','#e64b41','#2b9853','#368ced','#fdc442']
const MAX_BYTES = 12*1024*1024
function download(url,filename){const a=document.createElement('a');a.href=url;a.download=filename;document.body.appendChild(a);a.click();a.remove()}
export default function App(){
 const [file,setFile]=useState(null),[preview,setPreview]=useState(null),[result,setResult]=useState(null)
 const [health,setHealth]=useState(null),[model,setModel]=useState(null),[error,setError]=useState('')
 const [loading,setLoading]=useState(false),[drag,setDrag]=useState(false),[tab,setTab]=useState('overlay')
 const input=useRef(null)
 async function refresh(){try{const [a,b]=await Promise.all([getHealth(),getModel()]);setHealth(a);setModel(b)}catch(e){setHealth({model_loaded:false,error:e.message});setError(e.message)}}
 useEffect(()=>{refresh()},[])
 useEffect(()=>()=>{if(preview)URL.revokeObjectURL(preview)},[preview])
 function choose(f){setError('');setResult(null);if(!f)return
  if(!['image/png','image/jpeg','image/webp'].includes(f.type)){setError('Hanya PNG, JPG, atau WEBP.');return}
  if(f.size>MAX_BYTES){setError('Ukuran maksimal 12 MB.');return}
  setFile(f);setPreview(URL.createObjectURL(f));setTab('overlay')
 }
 async function run(){if(!file)return;setError('');setLoading(true);try{setResult(await analyzeImage(file));setTab('overlay')}catch(e){setError(e.message)}finally{setLoading(false);refresh()}}
 const score=result?.vegetation_percent
 return <div className="app">
  <aside className="sidebar">
   <div className="brand"><div className="brandmark"><Leaf size={22}/></div><div><strong>VEGETATION<span>COVER</span></strong><small>RESEARCH LAB · DAY 49</small></div></div>
   <div className="sectionlabel">WORKSPACE</div><div className="navactive"><Layers size={17}/> Segmentation Studio</div>
   <div className="sideline"/><div className="sectionlabel">MODEL STATUS</div>
   <div className="modelbox"><div className="row"><span className={health?.model_loaded?'dot good':'dot bad'}/><b>{health?.model_loaded?'Model ready':'Model unavailable'}</b></div><p>V3 · Residual U-Net</p><p>LandCover.ai · RGB / 5 classes</p><button onClick={refresh} className="inlinebtn"><RefreshCcw size={14}/> Refresh status</button></div>
   <div className="sidebarbottom"><ShieldCheck size={16}/> Research prototype <span>v0.1</span></div>
  </aside>
  <main className="content">
   <header><div><div className="eyebrow">100 DAYS OF PROJECTS / DAY 49</div><h1>Land Cover <span>Analysis</span></h1><p className="subtitle">Analyze aerial RGB imagery with the verified V3 segmentation model.</p></div><div className="statuspill"><span className={health?.model_loaded?'dot good':'dot bad'}/>{health?.model_loaded?'Inference online':'Inference offline'}</div></header>
   <div className="alertnote"><TriangleAlert size={16}/><span>Research prototype. Vegetation % describes image pixels, <b>not</b> geographic land area, NDVI, or field-validated accuracy.</span></div>
   <div className="workspace"><section className="panel"><div className="panelhead"><div><div className="step">01 · INPUT</div><h2>Source imagery</h2></div><FileImage size={20}/></div>
    <div className={`upload ${drag?'drag':''}`} onDragOver={e=>{e.preventDefault();setDrag(true)}} onDragLeave={()=>setDrag(false)} onDrop={e=>{e.preventDefault();setDrag(false);choose(e.dataTransfer.files[0])}} onClick={()=>input.current?.click()} role="button" tabIndex={0} onKeyDown={e=>e.key==='Enter'&&input.current?.click()}>
     {preview?<img src={preview} alt="Selected aerial image" className="uploadPreview"/>:<><div className="uploadicon"><CloudUpload size={30}/></div><strong>Drop an aerial image here</strong><p>or click to browse your device</p><span>JPG, PNG, WEBP · max 12 MB</span></>}
    </div><input ref={input} type="file" accept="image/png,image/jpeg,image/webp" hidden onChange={e=>choose(e.target.files[0])}/>
    {file&&<div className="selected"><FileImage size={16}/><span title={file.name}>{file.name}</span><button title="Remove" onClick={()=>{setFile(null);setResult(null);setPreview(null)}}><X size={16}/></button></div>}
    <button className="analyze" disabled={!file||loading||!health?.model_loaded} onClick={run}>{loading?'Analyzing image…':<><Activity size={18}/> Run segmentation</>}</button>
    {error&&<div className="error" role="alert"><TriangleAlert size={16}/>{error}</div>}
    {health&&!health.model_loaded&&<div className="smallnote">{health.error||'The model checkpoint is not ready.'} Check backend setup.</div>}
    <div className="infobox"><b>Model information</b><span>{model?.architecture||'V3 Residual U-Net'}</span><span>5 semantic classes · tiled inference</span></div>
   </section>
   <section className="panel resultpanel"><div className="panelhead"><div><div className="step">02 · OUTPUT</div><h2>Segmentation result</h2></div>{result&&<span className="success"><CheckCircle2 size={15}/> Complete</span>}</div>
    <div className="tabs">{['overlay','mask','original'].map(v=><button key={v} onClick={()=>setTab(v)} className={tab===v?'active':''}>{v==='overlay'?'Overlay':v==='mask'?'Mask':'Original'}</button>)}</div>
    <div className="resultimage">{result&&preview?<img alt={`${tab} visualization`} src={tab==='original'?preview:`data:image/png;base64,${tab==='mask'?result.mask_png_base64:result.overlay_png_base64}`}/>:<div className="resultempty"><Layers size={40}/><strong>Your analysis will appear here</strong><span>Upload an image and run segmentation</span></div>}</div>
    {result&&<><div className="resultactions"><button onClick={()=>download(`data:image/png;base64,${result.overlay_png_base64}`,'day49-overlay.png')}><ArrowDownToLine size={15}/> Overlay PNG</button><button onClick={()=>download(`data:image/png;base64,${result.mask_png_base64}`,'day49-mask.png')}><ArrowDownToLine size={15}/> Mask PNG</button><button onClick={()=>download(URL.createObjectURL(new Blob([JSON.stringify({...result,mask_png_base64:undefined,overlay_png_base64:undefined},null,2)],{type:'application/json'})),'day49-report.json')}><ArrowDownToLine size={15}/> Report JSON</button></div><div className="meta">{result.width} × {result.height} px <span>·</span> {result.inference_ms} ms <span>·</span> SHA256 verified checkpoint</div></>}
   </section></div>
   <section className="metrics"><div className="metricsheader"><div><div className="step">03 · INSIGHTS</div><h2>Land cover composition</h2></div>{result&&<div className="greenstat"><Leaf size={18}/><strong>{score?.toFixed(2)}%</strong><span>woodland pixels</span></div>}</div><div className="classgrid">{['background','building','woodland','water','road'].map((name,i)=><div className="classcard" key={name}><div className="classline"><span style={{background:COLORS[i]}}/><b>{LABELS[name]}</b></div><strong>{result?`${result.coverage_percent[name].toFixed(2)}%`:'—'}</strong><div className="bar"><div style={{width:`${result?result.coverage_percent[name]:0}%`,background:COLORS[i]}}/></div></div>)}</div></section>
   <footer>VegetationCover · Day 49 / 100 Days of Projects <span>V3 model · Validation selected · No blind test claim</span></footer>
  </main>
 </div>
}
