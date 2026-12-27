import { snapshot } from "./kernel.mjs"
const $ = id => document.getElementById(id)
const times = [70, 9, 43, 30, 84, 9, 61, 43, 50, 80, 24, 91]
const groups = [1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1]

async function playground(){
  const bytes = await (await fetch("windowjoin.wasm")).arrayBuffer()
  const {instance} = await WebAssembly.instantiate(bytes)
  const find = snapshot(instance.exports, groups, times)
  function render(){
    const g = +$("group").value, q = +$("time").value, d = +$("direction").value
    const row = find(g,q,d,$("exact").checked,+$("tol").value)
    $("tick").value = q
    $("answer").textContent = row < 0 ? "No match" : "Row "+row+" · t = "+times[row]
    $("track").replaceChildren()
    const seen = new Set()
    times.forEach((t,i)=>{
      if (g !== groups[i] || seen.has(t)) return
      seen.add(t)
      const point = document.createElement("button")
      const ids = times.flatMap((v,j)=> v===t && groups[j]===g ? [j] : [])
      point.textContent = t + (ids.length===2 ? "×2" : "")
      point.title = "Set probe to "+t+" · rows "+ids.join(", ")
      point.style.left = t+"%"
      if (ids.includes(row)) point.className = "hit"
      point.onclick = ()=>{$("time").value = t;render()}
      $("track").append(point)
    })
    $("track").style.setProperty("--tick",q+"%")
    $("explain").textContent = (row<0 ? "No eligible event in this window." : "Distance of "+Math.abs(times[row]-q)+" ticks.") +
      (d===2 ? " Equal distances favor the earlier event." : d===0 ? " Backward picks the last duplicate." : " Forward picks the first duplicate.")
  }
  for(const id of ["group","time","direction","exact","tol"]) $(id).oninput=render
  render()
}
playground().catch(()=>{$("answer").textContent="Unable to load WebAssembly"})

async function costs(){
  const all=await (await fetch("results.json")).json()
  function update(e){
    if (e?.target===$("rows") && $("rows").value==="10000000") $("width").value="1024"
    const dense=$("width").value==="1000000"
    if(dense) $("rows").value="1000000"
    const codes=$("codes").value, batches=$("batches")
    const firstOnly=codes==="shuffled"
    $("shape").disabled=codes==="many" || firstOnly
    if($("shape").disabled) $("shape").value="uniform"
    if(firstOnly || (dense && +batches.value>0)) batches.value="fresh"
    batches.disabled=firstOnly
    for(const opt of batches.options) opt.disabled=dense && +opt.value>0
    const fresh=batches.value==="fresh", k=fresh?0:+batches.value
    const key=[$("rows").value,$("shape").value,$("width").value,codes].join("-")
    const data=all[key+(fresh?"-fresh":"")]
    const layout={
      schedule:"Verified schedule · Each group repeats in the same position every round.",
      extended:"Eight-row pages · A new order each round requires storing individual row positions.",
      pages:"Group pages · The hot group appears nine times in every ten rows.",
      columns:"Columns · The general index sorts the original positions."
    }[data[0].strategy]
    const scope={
      compact:"1,024 compact codes.",
      wide:"1,024 signed codes spaced 104,729 apart.",
      irregular:"1,024 irregular int64 labels, including both signed endpoints.",
      many:"65,536 signed IDs, equally spaced.",
      shuffled:"65,536 irregular int64 labels. Both IDs and visit order change from the fixed case. First-call trials only."
    }[codes]
    $("layout").textContent=layout+" "+scope
    const current=data[0].ms[k], previous=data.at(-1).ms[k]
    $("total").textContent=current.toFixed(2)+" ms"
    $("change").textContent=previous>current ? (previous/current).toFixed(2)+"× faster"
      : previous===current ? "Equal" : (current/previous).toFixed(2)+"× slower"
    $("memory").textContent=(data[0].retained/1048576).toFixed(2)+" MiB"
    const best=data.reduce((a,b)=>a.ms[k]<b.ms[k]?a:b)
    const max=Math.max(...data.map(x=>x.ms[k]))
    $("chart").replaceChildren()
    for (const item of data) {
      const line=document.createElement("div")
      const bar=document.createElement("i")
      bar.style.setProperty("--width",100*item.ms[k]/max+"%")
      line.append(item.name,bar,item.ms[k].toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2})+" ms")
      if(item===best) line.className="fastest"
      $("chart").append(line)
    }
    const winner=best.name+" took the least total time in this run. "
    $("finding").textContent=winner+(fresh
      ? "Bars show median totals for five fresh snapshots. Windowjoin 0.4.0 took "+data[0].build.toFixed(3)+
        " ms to build and "+data[0].query.toFixed(3)+" ms for its first query, measured as separate medians. "+
        "The last bar shows the previous release."
      : "Windowjoin’s "+(dense?"single warm query took ":"median warm query over 100 batches took ")+
        data[0].warm.toFixed(3)+" ms. Each total includes setup once.")
  }
  for(const id of ["rows","shape","width","codes","batches"]) $(id).onchange=update
  update()
}
costs().catch(()=>{$("chart").textContent="See raw measurements below."})

function command(){
  const file="windowjoin-0.4.0-py3-none-"+$("platform").value+".whl"
  $("command").textContent="python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.4.0/"+file
}
$("platform").onchange=command
$("clipboard").onclick=async()=>{
  try {await navigator.clipboard.writeText($("command").textContent);$("clipboard").textContent="Copied"}
  catch {const r=document.createRange();r.selectNodeContents($("command"));getSelection().removeAllRanges();getSelection().addRange(r);$("clipboard").textContent="Select & copy"}
  setTimeout(()=>$("clipboard").textContent="Copy command",1800)
}
command()
