// Builds the favicons in public/ from public/icons/masryef-logo.svg: the M and the orange arc of the logo.
// Run from the repository root: node tools/make_favicon.cjs <tmpdir>, then
// convert <tmpdir>/f16.png <tmpdir>/f32.png <tmpdir>/f48.png public/favicon.ico
const fs=require('fs');const {chromium}=require('playwright');
(async()=>{
const src=fs.readFileSync('public/icons/masryef-logo.svg','utf8');
const ds=[...src.matchAll(/ d="([^"]+)"/g)].map(m=>m[1]);
const arc=ds[0]; const M=ds[1].split(/(?=M)/)[1].trim();
const s=0.283;
const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
<path fill="#F49830" fill-rule="evenodd" transform="translate(1.288 0.96) scale(${s})" d="${arc}"/>
<path fill="#709CD0" fill-rule="evenodd" transform="translate(3.25 -17.37)" d="${M}"/>
</svg>
`;
fs.writeFileSync('public/favicon.svg',svg);
const b=await chromium.launch();const p=await b.newPage();
const shot=async(size,out,bg,pad)=>{await p.setViewportSize({width:size,height:size});
 await p.setContent(`<html><body style="margin:0;background:${bg}"><img style="display:block;margin:${pad}px;width:${size-2*pad}px;height:${size-2*pad}px" src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}"></body></html>`);
 await p.screenshot({path:out,omitBackground:bg==='transparent'});};
for(const n of [16,32,48]) await shot(n,(process.argv[2]||'/tmp')+`/f${n}.png`,'transparent',0);
await shot(180,'public/apple-touch-icon.png','#ffffff',22);
await shot(192,'public/icon-192.png','#ffffff',24);
await shot(512,'public/icon-512.png','#ffffff',64);
await shot(256,(process.argv[2]||'/tmp')+'/preview.png','#fff',0);
await b.close();})();
