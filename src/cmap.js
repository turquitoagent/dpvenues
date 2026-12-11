
(function(){
var T=[[50,"Luna Park"],[746,"Astros"],[857,"Gran Rex"],[860,"Teatro Ópera",1],[960,"El Nacional"],[1155,"Broadway"],[1280,"Lola Membrives"],[1283,"Multiteatro"],[1343,"Metropolitan"],[1372,"Apolo"],[1530,"San Martín"],[1565,"Premier"],[1639,"Astral"],[1659,"Alvear"],[1660,"Paseo La Plaza"]];
var el=document.getElementById('cmap');if(!el)return;
function e(t){return t.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
var BG='#0d1215',CR='#EBE8D9',MU='#9A9C95',CU='#D08A3C';
function draw(){var W=el.clientWidth,v=W<760,H=v?Math.round(W*2.1):560,g='';
 // world coords: u = metres along Corrientes from Ópera (east negative), w = metres across (north negative)
 var M=1.3; // metres per street number
 var span=v?(H-40):(W-40), ppm=span/2650, cx=W/2, cy=H/2, sh=(940-860)*M; ang=v?0:-2.5*Math.PI/180;
 function P(u,w){u=u-sh;if(v){return [cx+w*ppm, cy+u*ppm]}var x=u*ppm,y=w*ppm;return [cx+x*Math.cos(ang)-y*Math.sin(ang), cy+x*Math.sin(ang)+y*Math.cos(ang)]}
 function U(n){return (860-n)*M*-1} // west positive
 g+='<rect width="'+W+'" height="'+H+'" fill="'+BG+'"/>';
 function ln(u0,w0,u1,w1,st,sw,da){var a=P(u0,w0),b=P(u1,w1);return '<line x1="'+a[0].toFixed(1)+'" y1="'+a[1].toFixed(1)+'" x2="'+b[0].toFixed(1)+'" y2="'+b[1].toFixed(1)+'" stroke="'+st+'" stroke-width="'+(sw||1)+'"'+(da?' stroke-dasharray="'+da+'"':'')+'/>'}
 var R=2600,blk=130;
 // water: Puerto Madero docks + river (east)
 var we=U(-60);var poly=[[we-60,-R],[we-60,R],[we-R,R],[we-R,-R]].map(function(p){return P(p[0],p[1]).map(function(z){return z.toFixed(1)}).join(',')}).join(' ');
 g+='<polygon points="'+poly+'" fill="rgba(110,150,190,.16)"/>';
 for(var d=0;d<4;d++){var u0=we-120-d*260;var pp=[[u0,-500+d*40],[u0,520-d*30],[u0-150,520-d*30],[u0-150,-500+d*40]].map(function(p){return P(p[0],p[1]).map(function(z){return z.toFixed(1)}).join(',')}).join(' ');g+='<polygon points="'+pp+'" fill="'+BG+'" stroke="rgba(110,150,190,.25)"/>'}
 g+=ln(we-60,-R,we-60,R,'rgba(110,150,190,.45)',1.5);
 // street grid
 for(var u=-R;u<=R;u+=blk){if(u<we)continue;g+=ln(u,-R,u,R,'rgba(235,232,217,.055)',1)}
 for(var w=-R;w<=R;w+=blk){g+=ln(we,w,R,w,'rgba(235,232,217,.055)',1)}
 // big avenues: 9 de Julio (wide), Callao, Alem, de Mayo
 g+=ln(U(1030),-R,U(1030),R,'rgba(235,232,217,.10)',ppm*90);
 g+=ln(U(1800),-R,U(1800),R,'rgba(235,232,217,.13)',2);
 g+=ln(U(200),-R,U(200),R,'rgba(235,232,217,.13)',2);
 g+=ln(we,6*blk,R,6*blk,'rgba(235,232,217,.11)',2,'6 5');
 // Corrientes
 g+=ln(U(-60),0,R,0,'rgba(235,232,217,.38)',3);
 // distance rings around Ópera
 var o=P(0,0);[[1000,'1 KM'],[500,'500 M']].forEach(function(r){var rr=r[0]*ppm;g+='<circle cx="'+o[0]+'" cy="'+o[1]+'" r="'+rr+'" fill="rgba(178,103,22,'+(r[0]===500?'.09':'.05')+')" stroke="rgba(208,138,60,.45)" stroke-dasharray="3 5"/><text x="'+(v?o[0]+6:o[0]-rr*0.94+10)+'" y="'+(v?o[1]-rr-6:o[1]+rr*0.34)+'" fill="'+MU+'" font-size="12" letter-spacing="1.5" font-family="Geist,system-ui">'+r[1]+'</text>'});
 // spokes
 T.forEach(function(t){if(t[2])return;var p=P(U(t[0]),(t[0]%2?-1:1)*16);g+='<line x1="'+o[0]+'" y1="'+o[1]+'" x2="'+p[0].toFixed(1)+'" y2="'+p[1].toFixed(1)+'" stroke="rgba(235,232,217,.10)"/>'});
 // dots + labels
 var ends={'-1':[-1e9,-1e9,-1e9,-1e9],'1':[-1e9,-1e9,-1e9,-1e9]},last={'-1':-1e9,'1':-1e9},pts=[];
 T.forEach(function(t,i){var op=t[2]===1,north=t[0]%2===1||t[0]===50,sg=north?-1:1,p=P(U(t[0]),sg*16);pts.push([p,op]);
   var nm=t[1],sub='Corrientes '+t[0];if(t[0]===50){sub='Bouchard 465'}
   var fs=op?17:14,wd=Math.max(nm.length*fs*0.56,sub.length*7);
   if(!v){var lane=0,lx=p[0]-wd/2;while(lane<3&&lx<ends[sg][lane]+14)lane++;ends[sg][lane]=lx+wd;var ly=p[1]+sg*(34+lane*44)+(sg>0?fs:-14);
     g+='<line x1="'+p[0].toFixed(1)+'" y1="'+p[1].toFixed(1)+'" x2="'+p[0].toFixed(1)+'" y2="'+(sg>0?ly-fs:ly+18).toFixed(1)+'" stroke="'+(op?'rgba(208,138,60,.6)':'rgba(235,232,217,.22)')+'"/>';
     g+='<text x="'+p[0].toFixed(1)+'" y="'+ly.toFixed(1)+'" text-anchor="middle" fill="'+(op?CU:CR)+'" font-size="'+fs+'" font-weight="'+(op?800:600)+'" paint-order="stroke" stroke="'+BG+'" stroke-width="4">'+e(nm)+'</text>';
     g+='<text x="'+p[0].toFixed(1)+'" y="'+(ly+15).toFixed(1)+'" text-anchor="middle" fill="'+MU+'" font-size="11.5" paint-order="stroke" stroke="'+BG+'" stroke-width="4">'+e(sub)+'</text>';}
   else{var ly2=Math.max(p[1]+4,last[sg]+34);last[sg]=ly2;var lx2=p[0]+sg*26,an=sg<0?'end':'start';
     g+='<line x1="'+p[0].toFixed(1)+'" y1="'+p[1].toFixed(1)+'" x2="'+(lx2-sg*4).toFixed(1)+'" y2="'+(ly2-5).toFixed(1)+'" stroke="'+(op?'rgba(208,138,60,.6)':'rgba(235,232,217,.22)')+'"/>';
     g+='<text x="'+lx2+'" y="'+ly2+'" text-anchor="'+an+'" fill="'+(op?CU:CR)+'" font-size="'+(op?15:13)+'" font-weight="'+(op?800:600)+'" paint-order="stroke" stroke="'+BG+'" stroke-width="4">'+e(nm)+'</text><text x="'+lx2+'" y="'+(ly2+13)+'" text-anchor="'+an+'" fill="'+MU+'" font-size="10.5" paint-order="stroke" stroke="'+BG+'" stroke-width="4">'+e(sub)+'</text>';}
 });
 pts.forEach(function(q){var p=q[0];if(q[1]){g+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="20" fill="rgba(208,138,60,.25)"/><circle cx="'+p[0]+'" cy="'+p[1]+'" r="12" fill="'+CU+'" fill-opacity=".95"/>'}else g+='<circle cx="'+p[0].toFixed(1)+'" cy="'+p[1].toFixed(1)+'" r="7" fill="'+CR+'" fill-opacity=".8"/>'});
 // Obelisco: Corrientes y 9 de Julio
 var ob=P(U(1030),0),k=v?0.8:1;
 g+='<text x="'+(ob[0]+(v?12:0)).toFixed(1)+'" y="'+(ob[1]-(v?-4:150)).toFixed(1)+'" text-anchor="'+(v?'start':'middle')+'" fill="'+MU+'" font-size="10" letter-spacing="2" font-family="Geist Mono,monospace" paint-order="stroke" stroke="'+BG+'" stroke-width="4">AV. 9 DE JULIO</text>';
 g+='<g transform="translate('+ob[0].toFixed(1)+','+ob[1].toFixed(1)+') scale('+k+')"><polygon points="0,-30 4,-24 5,0 -5,0 -4,-24" fill="'+CR+'"/><rect x="-9" y="0" width="18" height="3" fill="'+CR+'"/></g>';
 var lb=P(-R*0.62,0);if(!v)g+='<text x="'+(W-24)+'" y="'+(P(R,0)[1]-10)+'" text-anchor="end" fill="'+CU+'" font-size="13" font-weight="700" letter-spacing="2">AV. CORRIENTES</text>';
 el.innerHTML='<svg viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'">'+g+'</svg>';
}
draw();var ro=new ResizeObserver(function(){if(el.clientWidth!==el._w){el._w=el.clientWidth;draw()}});ro.observe(el);
})();
