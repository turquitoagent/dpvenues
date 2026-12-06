var CFG={
rosario:{cols:[["Campo","Floor","#E0683A"],["Platea baja","Lower stands","#8DC46A"],["Lounge y espacio de experiencia","Lounge and experience space","#F2CD5C"],["Palcos (26)","Boxes (26)","#D45AA6"]],extra:[["Visión restringida","Restricted view"],518],cfg:[
   {t:["Full arena","Full arena"],plan:"ros-plano-s1",r:[[6142,2852],[3572,3572],[120,120],[312,312]],vr:true},
   {t:["Medio arena 1","Half arena 1"],plan:"ros-plano-s2",r:[[4697,2104],[2838,2838],[120,120],[312,312]]},
   {t:["Medio arena 2","Half arena 2"],plan:"ros-plano-s3",r:[[3066,1384],[2124,2124],[120,120],[312,312]]},
   {t:["Medio arena 3","Half arena 3"],plan:"ros-plano-s4",r:[[1953,890],[1408,1408],[120,120],[312,312]]}
]},
cordoba:{cols:[["Campo","Floor","#E0683A"],["Platea baja","Lower stands","#8DC46A"],["Platea alta","Upper stands","#6FB3E8"],["Lounges (2)","Lounges (2)","#F2CD5C"],["Espacios de experiencia laterales","Side experience spaces","#9B7BE0"],["Palcos (36)","Boxes (36)","#D45AA6"]],extra:null,cfg:[
   {t:["Full arena","Full arena"],plan:"cba-plano-s1",r:[[5659,2960],[3331,3331],[2269,2269],[216,216],[196,196],[384,384]]},
   {t:["Full arena sin platea alta","Full arena, no upper stands"],plan:"cba-plano-s2",r:[[5659,2960],[3331,3331],null,[216,216],[196,196],[384,384]]},
   {t:["Medio arena 1","Half arena 1"],plan:"cba-plano-s3",r:[[2282,1144],[2008,2008],[1639,1639],[216,216],null,[384,384]]},
   {t:["Medio arena 2","Half arena 2"],plan:"cba-plano-s4",r:[[2282,1144],[2008,2008],null,[216,216],null,[384,384]]}
]},
palermo:{cols:[["Campo","Floor","#E0683A"],["Platea","Stalls","#8DC46A"],["Platea accesible","Accessible seating","#6FB3E8"],["Lounges VIP (3)","VIP lounges (3)","#F2CD5C"],["Palcos (30)","Boxes (30)","#D45AA6"]],extra:null,cfg:[
   {t:["Show de pie","Standing show"],plan:"mh-cen-sentado",ar:"2516/1664",r:[[2236,1026],[272,272],[22,22],[330,330],[282,282]]},
   {t:["Show sentado","Seated show"],plan:"mh-cen-sentado",ar:"2516/1664",r:[[2236,1026],[272,272],[22,22],[330,330],[282,282]]}
]}};
function bi(a,b){return '<span class="es">'+esc(a)+'</span><span class="en">'+esc(b)+'</span>'}
function num(n){return '<span class="es">'+n.toLocaleString('es-AR')+'</span><span class="en">'+n.toLocaleString('en-US')+'</span>'}
function sum(rows,i){var s=0;rows.forEach(function(r){if(r)s+=r[i]});return s}
function renderCfg(vid,i){
  var v=CFG[vid],c=v.cfg[i],el=document.getElementById('cfg-'+vid);
  var rows=c.r.map(function(r,j){var col=v.cols[j];return '<tr><td><span class="sw" style="background:'+col[2]+'"></span>'+bi(col[0],col[1])+'</td>'+(r?'<td>'+num(r[0])+'</td><td>'+num(r[1])+'</td>':'<td class="off">'+bi('Cerrado','Closed')+'</td><td class="off">'+bi('Cerrado','Closed')+'</td>')+'</tr>'}).join('');
  var tp=sum(c.r,0),ts=sum(c.r,1),foot='<tr><td>Total</td><td>'+num(tp)+'</td><td>'+num(ts)+'</td></tr>';
  if(c.vr&&v.extra){rows+='<tr class="extra"><td><span class="sw" style="background:#9B7BE0"></span>'+bi(v.extra[0][0],v.extra[0][1])+'</td><td>'+num(v.extra[1])+'</td><td>'+num(v.extra[1])+'</td></tr>';
    foot+='<tr class="extra"><td>'+bi('Total con visión restringida','Total incl. restricted view')+'</td><td>'+num(tp+v.extra[1])+'</td><td>'+num(ts+v.extra[1])+'</td></tr>'}
  el.innerHTML='<div><h3>'+(i+1)+' · '+bi(c.t[0],c.t[1])+'</h3><table class="t"><thead><tr><th>'+bi('Sector','Section')+'</th><th>'+bi('De pie','Standing')+'</th><th>'+bi('Sentado','Seated')+'</th></tr></thead><tbody>'+rows+'</tbody><tfoot>'+foot+'</tfoot></table></div>'+
    '<figure class="cplan" data-zoom'+(c.ar?' style="aspect-ratio:'+c.ar+';width:100%;height:auto;max-height:58vh"':'')+'><img src="fotos/'+c.plan+'.jpg" alt="Plano '+esc(c.t[0])+'"></figure>';
}
document.querySelectorAll('.tabs[data-v]').forEach(function(t){var vid=t.dataset.v;t.innerHTML=CFG[vid].cfg.map(function(c,i){return '<button type="button" role="tab" data-i="'+i+'" aria-selected="'+(i===0)+'">'+(i+1)+' · '+bi(c.t[0],c.t[1])+'</button>'}).join('');
 t.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;t.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-selected',x===b)});renderCfg(vid,+b.dataset.i)});renderCfg(vid,0)});
