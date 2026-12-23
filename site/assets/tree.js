// The record tree on the home page: one glass plate per record, hung in submission order from a brass helix.
// Geometry, light transport and the tone curve are baked in Blender (art/bake.py -> tree.bin); which plate is lit, and
// in what colour, comes from the synchronized data (scripts/tree.py -> tree.json). Plain WebGL2, no libraries.
// Without WebGL2 the stage shows a still of the same scene; without JavaScript, <noscript> does.
(() => {
  "use strict";
  const stage = document.getElementById("tree");
  if (!stage) return;
  const ui = document.getElementById("tree-ui");
  const $ = (k) => document.querySelector(`[data-tree="${k}"]`);
  const base = stage.dataset.base;
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const mix = (a, b, t) => a + (b - a) * t;
  const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

  let dead = false;
  const fallback = () => {
    if (dead) return;
    dead = true;
    stage.querySelector("canvas")?.remove();
    const im = new Image();
    im.src = stage.dataset.still;
    im.alt = stage.dataset.alt;
    im.className = "tree-still";
    stage.appendChild(im);
    ui.classList.remove("live");
    ui.querySelectorAll("[data-only]").forEach((b) => { b.disabled = true; b.removeAttribute("aria-pressed"); });
    delete ui.querySelector(".strip").dataset.show;
    stage.parentElement.classList.remove("near");
  };

  // ------------------------------------------------------------------ shaders
  const HEAD = (c) => `#version 300 es
precision highp float; precision highp int; precision highp usampler2D; precision highp sampler3D;
const float STEP=${c.step},DROP=${c.drop},RAD=${c.radius};
const float FW=${c.fil[0]},FT=${c.fil[1]},FH=${c.fil[2]},FR=${c.fil[3]},BR=${c.fil[4]};
uniform float uFocus; uniform vec3 uEye; uniform vec2 uLens; uniform vec2 uFog;
`.replace(/=(-?\d+)(?=[,;])/g, "=$1.0");

  const LEAF = `
uniform mat4 uVP; uniform usampler2D uLeaf; uniform int uN; uniform float uWave,uPick; uniform vec2 uHot;
uniform vec3 uRgb[3]; uniform vec3 uTypeGain; uniform vec4 uStateGain;
void frame(float i,out vec3 O,out vec3 ex,out vec3 ey){
  float a=(i-uFocus)*STEP; ey=vec3(cos(a),sin(a),0.); ex=vec3(ey.y,-ey.x,0.); O=ey*RAD-vec3(0.,0.,(i-uFocus)*DROP);
}
uvec4 leaf(int i,int row){ return i<0||i>=uN?uvec4(9u):texelFetch(uLeaf,ivec2(i&511,(i>>9)*2+row),0); }
float power(int i,uvec4 m){
  if(m.x>2u) return 0.;
  float w=clamp((uWave-float(i))*.14,0.,1.); w*=w*(3.-2.*w);
  w*=uTypeGain[int(m.x)]*uStateGain[int(m.y)];
  return w*(1.+uHot.y*(1.-step(.5,abs(float(i)-uHot.x))));
}
vec3 glow(int i){ uvec4 m=leaf(i,1); return m.y==0u?uRgb[int(m.x)]*power(i,m):vec3(0.); }
float fog(float z){ return 1.-smoothstep(uFog.x,uFog.y,abs(z)); }
`;

  // Five softboxes, the same ones as in art/scene.py, looked up analytically by reflected rays.
  const STUDIO = `
uniform vec3 uLp[5],uLx[5],uLy[5],uLn[5],uLc[5]; uniform vec2 uLs[5];
float soft(float x){ return x*inversesqrt(1.+x*x); }
vec3 studio(vec3 p,vec3 d,float k){
  vec3 s=vec3(0.);
  for(int i=0;i<5;i++){
    float c=dot(d,uLn[i]);
    if(c<-.02){
      vec3 h=uLp[i]-p; float t=dot(h,uLn[i])/c;
      h=d*t-h; float w=t*k+.03,x=dot(h,uLx[i]),y=dot(h,uLy[i]);
      s+=uLc[i]*step(0.,t)*.25*(soft((uLs[i].x+x)/w)+soft((uLs[i].x-x)/w))*(soft((uLs[i].y+y)/w)+soft((uLs[i].y-y)/w));
    }
  }
  return s;
}
float coc(){ return uLens.x*(uLens.y-gl_FragCoord.w); }
`;

  const METAL_VS = (c) => HEAD(c) + LEAF + `
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec4 aA; layout(location=3) in vec4 aB;
layout(location=4) in float aI;
uniform int uPart,uEnd;
out vec3 vW; centroid out vec3 vN,vL,vM; out vec3 vG; out float vS; flat out uvec4 vD; flat out float vI;
void main(){
  int i=int(aI+.5);
  vL=aP; vM=aN; vI=aI; vD=leaf(i,1);
  if(uPart==2&&(i%${c.treeSize}==${c.treeSize - 1}||i>=uEnd)){ gl_Position=vec4(0.,0.,2.,1.); return; }
  vec3 O,ex,ey; frame(aI,O,ex,ey);
  vec3 p=uPart==1&&i%${c.treeSize}==0?aP*${(c.root / c.node).toFixed(4)}:aP;
  vW=O+ex*p.x+ey*p.y+vec3(0.,0.,p.z);
  vN=ex*aN.x+ey*aN.y+vec3(0.,0.,aN.z);
  vec4 a=aA*aA*${c.transportMax.toFixed(6)}; vec2 b=aB.xy*aB.xy*${c.transportMax.toFixed(6)};
  vec3 up=vec3(0.); for(int k=30;k<35;k++) up+=glow(i-k);
  vG=glow(i)*a.x+glow(i-1)*a.y+glow(i+1)*a.z+.5*(glow(i-2)+glow(i-3))*a.w+.5*(glow(i+2)+glow(i+3))*b.x+.2*up*b.y;
  vS=aB.z;
  gl_Position=uVP*vec4(vW,1.);
}`;

  const METAL_FS = (c) => HEAD(c) + STUDIO + `
uniform int uPart; uniform sampler2D uGlyph; uniform vec4 uTune;
in vec3 vW; centroid in vec3 vN,vL,vM; in vec3 vG; in float vS; flat in uvec4 vD; flat in float vI;
layout(location=0) out vec4 oC; layout(location=1) out vec4 oK;
float h21(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1.,0.)),f.x),mix(h21(i+vec2(0.,1.)),h21(i+1.),f.x),f.y); }
int glyph(int k){
  if(k==3) return 10;
  if(k<3) return vD.x==0u?(k==0?13:k==1?15:11):vD.x==1u?(k==0?16:k==1?12:17):(k==0?14:k==1?16:17);
  int n=int(vD.z); for(int j=9;j>k;j--) n/=10; return n%10;
}
void main(){
  vec3 n=normalize(vN),v=normalize(vW-uEye);
  vec2 q=uPart==0?vec2(vL.x*4.+vI*7.3,(vL.z+vL.y)*150.):uPart==1?vL.xz*90.:vec2(atan(vM.z,vM.y)*9.,vL.x*5.+vI);
  float lod=clamp(1.4-fwidth(q.y)*1.6,0.,1.);
  float br=mix(.5,vn(q),lod);
  n=normalize(n+vec3(0.,0.,(br-.5)*.05));
  float rough=mix(.17,.34,br),k=rough*rough*uTune.x;
  vec3 r=reflect(v,n);
  vec3 F0=vec3(.78,.60,.36),F=F0+(1.-F0)*pow(1.-clamp(-dot(v,n),0.,1.),5.);
  vec3 L=studio(vW,r,k)*uTune.y+studio(vW,r,.7)*uTune.z;
  float sky=mix(.12,1.,vS);
  vec3 col=F*(L*sky+vG*uTune.w);
  if(uPart==0){
    // record ID, filled with enamel
    float x=-vL.x/${c.text[1]}+5.; int k2=int(floor(x));
    vec2 g=vec2((fract(x)-.5)*${c.text[1]},vL.z-(${(c.cap[3] - c.cap[1] / 2).toFixed(5)}))/${c.text[0]};
    float w=fwidth(vL.x)*${(c.glyph[0] / c.glyph[3] / c.text[0]).toFixed(2)}+.35;
    if(k2>=0&&k2<10&&vD.x<3u&&vM.y>.9&&abs(g.y)<.44){
      float s=(textureLod(uGlyph,vec2((float(glyph(k2))+.5+g.x/${c.glyph[3]})/${c.glyphs.length}.,.5+g.y*${(c.glyph[0] / c.glyph[3] / c.glyph[1]).toFixed(5)}),0.).r-.5)*${(c.glyph[2] * 2).toFixed(1)};
      float ink=clamp(s/w+.5,0.,1.);
      col=mix(col,vec3(.012,.011,.01)+studio(vW,r,.5)*.03,ink*.94);
    }
  }
  oC=vec4(col*fog(vW.z),1.); oK=vec4(coc(),1.,0.,1.);
}`.replace("void main(){", "float fog(float z){ return 1.-smoothstep(uFog.x,uFog.y,abs(z)); }\nvoid main(){");

  const GLASS_VS = (c) => HEAD(c) + LEAF + `
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=4) in float aI;
uniform vec3 uWaitRgb,uFailRgb; uniform vec4 uEmit;
centroid out vec3 vP,vN; out vec3 vW; flat out vec3 vE,vLine,vBead; flat out vec2 vA; flat out uvec4 vD; flat out vec3 vK;
void main(){
  int i=int(aI+.5);
  vec3 O,ex,ey; frame(aI,O,ex,ey);
  vP=aP; vN=aN; vW=O+ex*aP.x+ey*aP.y+vec3(0.,0.,aP.z);
  vec3 d=uEye-O; vE=vec3(dot(d,ex),dot(d,ey),d.z); vA=ey.xy;
  uvec4 m=leaf(i,1); vD=leaf(i,0);
  float w=power(i,m);
  vLine=vec3(0.); vBead=vec3(0.);
  if(m.y==0u){ vLine=uRgb[int(m.x)]*uEmit.x*w; vBead=(.12+.88*uRgb[int(m.x)])*uEmit.y*w; }
  else if(m.y==1u) vBead=uWaitRgb*uEmit.z*w;
  else if(m.y==2u) vBead=uFailRgb*uEmit.w*w;
  else if(m.y==3u) vBead=vec3(.3,.34,.42)*uEmit.z*w;
  vK=vec3(m.y<4u?1.:0.,fog(O.z-.8),1.-step(.5,abs(aI-uPick)));
  gl_Position=uVP*vec4(vW,1.);
}`;

  const GLASS_FS = (c) => HEAD(c) + STUDIO + `
uniform vec3 uGrad; uniform sampler2D uBack; uniform vec2 uView; uniform float uFront; uniform vec3 uEdge; uniform vec4 uBend; uniform vec2 uPulse;
centroid in vec3 vP,vN; in vec3 vW; flat in vec3 vE,vLine,vBead; flat in vec2 vA; flat in uvec4 vD; flat in vec3 vK;
layout(location=0) out vec4 oC; layout(location=1) out vec4 oK;
const float SP=31./FW;
float cover(float x,float r,float w){ return clamp((min(x+w,r)-max(x-w,-r))/(2.*w),0.,1.); }
void main(){
  vec3 v=normalize(vP-vE),n=normalize(vN);
  float cs=clamp(-dot(v,n),0.,1.),F=.035+.965*pow(1.-cs,5.);
  vec3 rl=reflect(v,n),R=vec3(vA.y*rl.x+vA.x*rl.y,-vA.x*rl.x+vA.y*rl.y,rl.z);
  float T=(1.-F)*(1.-F)*.9;
  // polished edges carry light out of the plate; their reflections are softened so thin bevels do not sparkle
  float ed=1.-smoothstep(.5,.985,abs(n.y));
  vec3 col=min(studio(vW,R,mix(.02,.55,ed))*F*(1.+T),mix(9.,.9,ed));
  // where the refracted ray meets the plane the chains lie in
  vec3 t=refract(v,n,1./1.46);
  float s=clamp(-vP.y/(abs(t.y)<1e-3?1e-3:t.y),0.,.5);
  vec2 q=vP.xz+t.xz*s,w=clamp(fwidth(q)*.62,2e-4,.03);
  // once chains are closer than a couple of pixels, average over whole chain spacings: no shimmer, no moire
  float dc=w.x*SP; dc=dc>.5?min(ceil(dc*2.)*.5,2.):mix(dc,.5,smoothstep(.24,.36,dc)); w.x=dc/SP;
  float u=15.5-q.x*SP,du=dc+.4;
  int c0=max(int(ceil(u-du)),0),c1=min(int(floor(u+du)),31);
  vec3 e=vec3(0.);
  if(vK.x>0.&&abs(q.x)<.24) for(int j=0;j<5;j++){
    int k=c0+j; if(k>c1) break;
    uint word=vD[k>>3]; float dg=float((word>>uint(28-4*(k&7)))&15u);
    float zc=FT-FH+FH*dg/15.,x=(u-float(k))/SP,y=q.y-zc;
    float up=clamp(y/w.y*.5+.5,0.,1.),lo=step(FT-FH,q.y);
    float a=cover(x,FR,w.x);
    e+=vLine*a*up*(uGrad.x+uGrad.y*exp(-max(y,0.)*uGrad.z));
    e+=(1.-up)*lo*cover(x,FR*.45,w.x)*vec3(.05,.052,.056);
    if(vLine.x+vLine.y+vLine.z<.001) e+=up*cover(x,FR*.45,w.x)*vec3(.05,.052,.056);
    float r=length(vec2(x,y)),bw=max(min(w.x,.012),w.y);
    e+=(vBead-vLine*a*.5)*clamp((BR-r)/bw*.5+.5,0.,1.)*min(1.,BR*BR*2.2/(bw*bw));
    // hashing up to the public key: a pulse climbs each chain of the chosen plate
    float zh=mix(dg,15.,1.)*0.+dg+uPulse.x*15.,zp=FT-FH+FH*min(zh,15.6)/15.;
    e+=vK.z*uPulse.y*a*up*(vLine*3.+.15)*exp(-pow((q.y-zp)/.035,2.));
  }
  col+=e*(1.-F);
  float h=clamp((vP.z-FT+FH)/FH,0.,1.);
  vec3 lit=vLine*mix(uEdge.x,uEdge.y,h)+uEdge.z*vK.x+vK.z*vec3(.62,.55,.42);
  // just inside the bevel, where it can be antialiased by its exact distance
  vec2 pr=abs(vec2(vP.x,vP.z-(${(c.plate[3] - c.plate[1] / 2).toFixed(5)})))-vec2(${(c.plate[0] / 2 - 0.03).toFixed(4)},${(c.plate[1] / 2 - 0.03).toFixed(4)});
  float bd=length(max(pr,0.))+min(max(pr.x,pr.y),0.)-.03,bw=clamp(length(vec2(dFdx(bd),dFdy(bd)))*.62,1e-4,.02);
  col+=(ed*.7+(1.-ed)*cover(bd+.0095,.0026,bw)*1.25)*lit;
  float al=mix(1.-T,.6,ed);
  // plates facing us bend what is behind them; at the sides, where plates overlap, they only tint it
  float fc=uFront*smoothstep(.62,.86,vA.x);
  if(fc>0.){
    vec2 uv=gl_FragCoord.xy*uView+vec2(n.x*vA.x,-n.z)*uBend.xy;
    vec3 b=textureLod(uBack,clamp(uv,.002,.998),uBend.z).rgb*uBend.w;
    col+=b*T*fc; al=mix(al,1.,fc);
  }
  oC=vec4(col*vK.y,al*vK.y); oK=vec4(coc(),1.,0.,1.);
}`;

  const QUAD_VS = `#version 300 es
out vec2 vU; void main(){ vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2)); vU=p; gl_Position=vec4(p*2.-1.,0.,1.); }`;
  const POST = `#version 300 es
precision highp float; precision highp sampler3D; in vec2 vU;`;

  // Lens blur for the far side of the helix.
  const BLUR_FS = POST + `
uniform sampler2D uC,uK; uniform vec2 uPx; uniform vec3 uR; out vec4 o;
void main(){
  float R=uR.x; vec3 s=vec3(0.); float w=0.;
  float a0=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283;
  for(int k=0;k<40;k++){
    float q=sqrt((float(k)+.5)/40.),a=float(k)*2.39996+a0*.15; vec2 uv=vU+vec2(cos(a),sin(a))*q*R*uPx;
    float r=min(abs(textureLod(uK,uv,0.).r)*uR.z,R),g=smoothstep(q*R-1.5,q*R+.5,r)*(R*R)/(r*r+1.)*(.8+.5*q*q);
    s+=textureLod(uC,uv,uR.y).rgb*g; w+=g;
  }
  o=vec4(s/max(w,1e-3),1.);
}`;
  const TILE_FS = POST + `
uniform sampler2D uK; uniform int uMode; out vec4 o;
void main(){
  ivec2 p=ivec2(gl_FragCoord.xy); float m=0.;
  if(uMode==0){ for(int y=0;y<4;y++) for(int x=0;x<4;x++){ vec2 k=texelFetch(uK,min(p*8+ivec2(x,y)*2+1,textureSize(uK,0)-1),0).rg; m=max(m,k.g<.02?0.:abs(k.r/k.g)); } }
  else for(int y=-1;y<2;y++) for(int x=-1;x<2;x++) m=max(m,texelFetch(uK,clamp(p+ivec2(x,y),ivec2(0),textureSize(uK,0)-1),0).r);
  o=vec4(m,0.,0.,1.);
}`;
  const DOF_FS = POST + `
uniform sampler2D uC,uK,uT; uniform vec2 uPx; out vec4 o;
float K(vec2 u){ vec2 k=textureLod(uK,u,0.).rg; return k.g<.02?100.:k.r/k.g; }
void main(){
  vec3 c=textureLod(uC,vU,0.).rgb; float R=min(textureLod(uT,vU,0.).r,14.);
  if(R<.6){ o=vec4(c,1.); return; }
  float kc=K(vU),rc=abs(kc); vec3 s=c;
  float a0=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))*6.283;
  for(int k=0;k<22;k++){
    float q=sqrt((float(k)+.5)/22.)*R,a=float(k)*2.39996+a0; vec2 uv=vU+vec2(cos(a),sin(a))*q*uPx;
    float ks=K(uv),rs=ks>kc?min(abs(ks),rc):abs(ks);
    s+=mix(c,textureLod(uC,uv,0.).rgb,smoothstep(q-1.,q+.4,rs));
  }
  o=vec4(s/23.,1.);
}`;
  const DOWN_FS = POST + `
uniform sampler2D uC; uniform vec2 uPx; out vec4 o;
void main(){ vec3 s=textureLod(uC,vU,0.).rgb*4.;
  s+=textureLod(uC,vU+uPx,0.).rgb+textureLod(uC,vU-uPx,0.).rgb+textureLod(uC,vU+vec2(uPx.x,-uPx.y),0.).rgb+textureLod(uC,vU+vec2(-uPx.x,uPx.y),0.).rgb;
  o=vec4(min(s/8.,vec3(24.)),1.); }`;
  const UP_FS = POST + `
uniform sampler2D uC; uniform vec2 uPx; uniform float uW; out vec4 o;
void main(){ vec3 s=vec3(0.); vec2 h=uPx;
  s+=textureLod(uC,vU+vec2(-2.*h.x,0.),0.).rgb+textureLod(uC,vU+vec2(2.*h.x,0.),0.).rgb+textureLod(uC,vU+vec2(0.,2.*h.y),0.).rgb+textureLod(uC,vU+vec2(0.,-2.*h.y),0.).rgb;
  s+=2.*(textureLod(uC,vU+h,0.).rgb+textureLod(uC,vU-h,0.).rgb+textureLod(uC,vU+vec2(h.x,-h.y),0.).rgb+textureLod(uC,vU+vec2(-h.x,h.y),0.).rgb);
  o=vec4(s/12.*uW,1.); }`;
  const COPY_FS = POST + `uniform sampler2D uC; uniform float uW; layout(location=0) out vec4 o; layout(location=1) out vec4 k; void main(){ o=vec4(textureLod(uC,vU,0.).rgb*uW,1.); k=vec4(0.,0.,0.,1.); }`;
  const FINAL_FS = (c) => POST + `
uniform sampler2D uC,uB,uT; uniform sampler3D uLut; uniform vec4 uMask; uniform vec3 uMix; uniform vec2 uPx; out vec4 o;
void main(){
  vec3 c=textureLod(uC,vU,0.).rgb; float R=smoothstep(1.,3.,textureLod(uT,vU,0.).r);
  if(R>0.) c=mix(c,(textureLod(uC,vU+uPx*vec2(.8,.3),0.).rgb+textureLod(uC,vU+uPx*vec2(-.3,.8),0.).rgb+textureLod(uC,vU+uPx*vec2(-.8,-.3),0.).rgb+textureLod(uC,vU+uPx*vec2(.3,-.8),0.).rgb)*.25,R);
  c+=textureLod(uB,vU,0.).rgb*uMix.x;
  c*=uMix.y;
  vec3 l=(log2(max(c,vec3(1e-5)))-(${c.lut[1].toFixed(1)}))/${(c.lut[2] - c.lut[1]).toFixed(1)};
  c=textureLod(uLut,(clamp(l,0.,1.)*${(c.lut[0] - 1).toFixed(1)}+.5)/${c.lut[0].toFixed(1)},0.).rgb;
  c*=mix(1.,smoothstep(uMask.x,uMask.y,vU.x),uMask.z)*smoothstep(0.,uMask.w,vU.y);
  float g=fract(52.9829189*fract(dot(gl_FragCoord.xy+uMix.z*vec2(5.588,3.17),vec2(.06711056,.00583715))));
  c+=(g-.5)*(.012*smoothstep(.0,.25,c.g+c.r)+1./255.);
  const vec3 bg=vec3(11.,12.,14.)/255.;
  o=vec4(1.-(1.-clamp(c,0.,1.))*(1.-bg),1.);
}`;

  // ------------------------------------------------------------------ small vector helpers (z is up, as in Blender)
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const norm = (a) => { const l = Math.hypot(...a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
  const mix3 = (a, b, t) => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];

  // ------------------------------------------------------------------ start
  const start = async () => {
    const canvas = document.createElement("canvas");
    const gl = canvas.getContext("webgl2", { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: "high-performance", failIfMajorPerformanceCaveat: true });
    if (!gl || !(gl.getExtension("EXT_color_buffer_float") || gl.getExtension("EXT_color_buffer_half_float")) || !window.DecompressionStream) return fallback();
    const ask = async (u) => { const r = await fetch(base + u); if (!r.ok) throw new Error(`${u}: ${r.status}`); return r; };
    const [raw, data] = await Promise.all([
      ask(stage.dataset.bin).then((r) => r.blob()).then((z) => new Response(z.stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()),
      ask(stage.dataset.json).then((r) => r.json()),
    ]);
    const hl = new DataView(raw).getUint32(0, true), C = JSON.parse(new TextDecoder().decode(new Uint8Array(raw, 4, hl))), blob = 4 + hl;
    C.step = 2 * Math.PI / C.perTurn;
    const L = data.leaves, N = L.length, END = Math.ceil(N / C.treeSize) * C.treeSize - 1;

    // programs, compiled in parallel where the browser can
    const par = gl.getExtension("KHR_parallel_shader_compile");
    const make = (vs, fs) => {
      const p = gl.createProgram();
      for (const [t, src] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) {
        const s = gl.createShader(t);
        gl.shaderSource(s, src);
        gl.compileShader(s);
        gl.attachShader(p, s);
      }
      gl.linkProgram(p);
      return p;
    };
    const progs = {
      metal: make(METAL_VS(C), METAL_FS(C)), glass: make(GLASS_VS(C), GLASS_FS(C)), blur: make(QUAD_VS, BLUR_FS), tile: make(QUAD_VS, TILE_FS),
      dof: make(QUAD_VS, DOF_FS), down: make(QUAD_VS, DOWN_FS), up: make(QUAD_VS, UP_FS), copy: make(QUAD_VS, COPY_FS), final: make(QUAD_VS, FINAL_FS(C)),
    };
    if (par) while (!Object.values(progs).every((p) => gl.getProgramParameter(p, par.COMPLETION_STATUS_KHR))) await new Promise((r) => setTimeout(r, 16));
    const P = {};
    for (const [k, p] of Object.entries(progs)) {
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) {
        const logs = gl.getAttachedShaders(p).map((s) => gl.getShaderInfoLog(s)).join("\n");
        throw new Error(`${k}: ${gl.getProgramInfoLog(p)}\n${logs}`);
      }
      const u = {};
      for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) {
        const a = gl.getActiveUniform(p, i).name;
        u[a.replace("[0]", "")] = gl.getUniformLocation(p, a);
      }
      P[k] = { p, u };
    }

    // meshes
    const inst = gl.createBuffer(), order = new Float32Array(1024);
    gl.bindBuffer(gl.ARRAY_BUFFER, inst);
    gl.bufferData(gl.ARRAY_BUFFER, order.byteLength, gl.DYNAMIC_DRAW);
    const mesh = {};
    for (const [k, m] of Object.entries(C.mesh)) {
      const vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      const attr = (loc, at, size, type, normed, bytes) => {
        gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
        gl.bufferData(gl.ARRAY_BUFFER, new Uint8Array(raw, blob + at, bytes), gl.STATIC_DRAW);
        gl.enableVertexAttribArray(loc);
        gl.vertexAttribPointer(loc, size, type, normed, 0, 0);
      };
      attr(0, m.pos, 3, gl.FLOAT, false, m.n * 12);
      attr(1, m.nor, 4, gl.BYTE, true, m.n * 4);
      if (m.tr !== undefined) {
        attr(2, m.tr, 4, gl.UNSIGNED_BYTE, true, m.n * 8);
        gl.vertexAttribPointer(2, 4, gl.UNSIGNED_BYTE, true, 8, 0);
        gl.enableVertexAttribArray(3);
        gl.vertexAttribPointer(3, 4, gl.UNSIGNED_BYTE, true, 8, 4);
      }
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint8Array(raw, blob + m.idx, m.i * 2), gl.STATIC_DRAW);
      gl.enableVertexAttribArray(4);
      gl.vertexAttribDivisor(4, 1);
      mesh[k] = { vao, n: m.i };
    }
    gl.bindVertexArray(null);
    const empty = gl.createVertexArray();

    // textures
    const tex = (target, filter, wrap = gl.CLAMP_TO_EDGE) => {
      const t = gl.createTexture();
      gl.bindTexture(target, t);
      gl.texParameteri(target, gl.TEXTURE_MIN_FILTER, filter);
      gl.texParameteri(target, gl.TEXTURE_MAG_FILTER, filter === gl.LINEAR_MIPMAP_LINEAR ? gl.LINEAR : filter);
      for (const a of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T, gl.TEXTURE_WRAP_R]) gl.texParameteri(target, a, wrap);
      return t;
    };
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    const rows = 2 * Math.ceil(N / 512), px = new Uint32Array(512 * rows * 4);
    const TYPE = data.types, STATE = data.states;
    L.forEach((l, i) => {
      const at = ((i >> 9) * 2 * 512 + (i & 511)) * 4;
      for (let k = 0; k < 4; k++) px[at + k] = parseInt(l[4].slice(k * 8, k * 8 + 8), 16);
      px.set([l[1], l[2], Number(l[0].slice(4)), 0], at + 512 * 4);
    });
    const leafTex = tex(gl.TEXTURE_2D, gl.NEAREST);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32UI, 512, rows, 0, gl.RGBA_INTEGER, gl.UNSIGNED_INT, px);
    const glyphTex = tex(gl.TEXTURE_2D, gl.LINEAR), gw = C.glyph[0] * C.glyphs.length, gh = C.glyph[1];
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.R8, gw, gh, 0, gl.RED, gl.UNSIGNED_BYTE, new Uint8Array(raw, blob + C.atlas, gw * gh));
    const lutTex = tex(gl.TEXTURE_3D, gl.LINEAR), ln = C.lut[0];
    gl.texImage3D(gl.TEXTURE_3D, 0, gl.RGB8, ln, ln, ln, 0, gl.RGB, gl.UNSIGNED_BYTE, new Uint8Array(raw, blob + C.lutAt, ln ** 3 * 3));

    // studio lights, relative to the camera's side of the helix (see lights() in art/scene.py)
    const LIGHTS = C.lights.map(([az, r, h, sx, sy, power, rgb]) => {
      const a = az * Math.PI / 180, p = [r * Math.cos(a), r * Math.sin(a), h], n = norm([-p[0], -p[1], -p[2]]), x = norm(cross(n, [0, 0, 1]));
      return { p, n, x, y: cross(x, n), s: [sx / 2, sy / 2], c: rgb.map((v) => v * power / (sx * sy * Math.PI)) };
    });
    const flat = (k) => new Float32Array(LIGHTS.flatMap((l) => l[k]));
    const typeRgb = new Float32Array(TYPE.flatMap((t) => C.rgb[t]));
    for (const k of ["metal", "glass"]) {
      const { p, u } = P[k];
      gl.useProgram(p);
      gl.uniform3fv(u.uLp, flat("p")); gl.uniform3fv(u.uLx, flat("x")); gl.uniform3fv(u.uLy, flat("y")); gl.uniform3fv(u.uLn, flat("n"));
      gl.uniform3fv(u.uLc, flat("c")); gl.uniform2fv(u.uLs, flat("s"));
      gl.uniform3fv(u.uRgb, typeRgb);
      gl.uniform1i(u.uN, N); gl.uniform1i(u.uLeaf, 0); gl.uniform1i(u.uGlyph ?? null, 1); gl.uniform1i(u.uBack ?? null, 1);
      gl.uniform1i(u.uEnd ?? null, END);
      gl.uniform3fv(u.uWaitRgb ?? null, C.wait); gl.uniform3fv(u.uFailRgb ?? null, C.fail); gl.uniform4fv(u.uEmit ?? null, C.emit);
    }
    for (const [k, names] of [["blur", ["uC", "uK"]], ["tile", ["uK"]], ["dof", ["uC", "uK", "uT"]], ["down", ["uC"]], ["up", ["uC"]], ["copy", ["uC"]], ["final", ["uC", "uB", "uLut", "uT"]]]) {
      gl.useProgram(P[k].p);
      names.forEach((n, i) => gl.uniform1i(P[k].u[n], i));
    }

    // render targets
    const maxS = Math.max(0, ...gl.getInternalformatParameter(gl.RENDERBUFFER, gl.RGBA16F, gl.SAMPLES));
    let T = null, W = 0, H = 0, quality = 1;
    const target = (w, h, specs, depth) => {
      const fb = gl.createFramebuffer(), t = specs.map(([ifmt, fmt, filter]) => {
        const x = tex(gl.TEXTURE_2D, filter);
        gl.texStorage2D(gl.TEXTURE_2D, filter === gl.LINEAR_MIPMAP_LINEAR ? Math.floor(Math.log2(Math.max(w, h))) + 1 : 1, ifmt, w, h);
        return x;
      });
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
      t.forEach((x, i) => gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0 + i, gl.TEXTURE_2D, x, 0));
      const rb = [];
      if (depth) {
        rb.push(gl.createRenderbuffer());
        gl.bindRenderbuffer(gl.RENDERBUFFER, rb[0]);
        gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, w, h);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, rb[0]);
      }
      gl.drawBuffers(t.map((_, i) => gl.COLOR_ATTACHMENT0 + i));
      return { fb, t, rb, w, h };
    };
    const msaa = (w, h, s) => {
      const fb = gl.createFramebuffer(), rb = [];
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
      [[gl.RGBA16F, gl.COLOR_ATTACHMENT0], [gl.RG16F, gl.COLOR_ATTACHMENT1], [gl.DEPTH_COMPONENT24, gl.DEPTH_ATTACHMENT]].forEach(([f, at]) => {
        const r = gl.createRenderbuffer();
        rb.push(r);
        gl.bindRenderbuffer(gl.RENDERBUFFER, r);
        gl.renderbufferStorageMultisample(gl.RENDERBUFFER, s, f, w, h);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, at, gl.RENDERBUFFER, r);
      });
      gl.drawBuffers([gl.COLOR_ATTACHMENT0, gl.COLOR_ATTACHMENT1]);
      return { fb, t: [], rb, w, h };
    };
    const drop = (t) => { gl.deleteFramebuffer(t.fb); t.t.forEach((x) => gl.deleteTexture(x)); t.rb.forEach((x) => gl.deleteRenderbuffer(x)); };
    const HDR = [gl.RGBA16F, gl.RGBA, gl.LINEAR], COC = [gl.RG16F, gl.RG, gl.NEAREST];
    const resize = () => {
      const cw = Math.max(1, stage.clientWidth), ch = Math.max(1, stage.clientHeight);
      const s = Math.min(Math.min(devicePixelRatio || 1, 2), Math.sqrt(3.4e6 / (cw * ch))) * quality;
      const w = Math.max(2, Math.round(cw * s)), h = Math.max(2, Math.round(ch * s));
      if (T && w === W && h === H) return;
      W = canvas.width = w; H = canvas.height = h;
      if (T) Object.values(T).flat().forEach(drop);
      const hw = Math.ceil(w / 2), hh = Math.ceil(h / 2);
      T = {
        back: target(hw, hh, [[gl.RGBA16F, gl.RGBA, gl.LINEAR_MIPMAP_LINEAR], COC], true),
        soft: target(hw, hh, [[gl.RGBA16F, gl.RGBA, gl.LINEAR_MIPMAP_LINEAR]]),
        ms: msaa(w, h, Math.min(4, maxS)),
        color: target(w, h, [HDR]), coc: target(w, h, [COC]),
        tileA: target(Math.ceil(w / 8), Math.ceil(h / 8), [COC]), tileB: target(Math.ceil(w / 8), Math.ceil(h / 8), [[gl.R16F, gl.RED, gl.LINEAR]]),
        sharp: target(w, h, [HDR]),
        bloom: Array.from({ length: 6 }, (_, i) => target(Math.max(2, w >> (i + 1)), Math.max(2, h >> (i + 1)), [HDR])),
      };
    };

    // ---------------------------------------------------------------- camera
    const view = { f: 0, zoom: 0, px: 0, py: 0, lift: 0 }, cam = {};
    const aim = () => {
      const cw = stage.clientWidth, ch = stage.clientHeight, wide = cw >= 900, z = view.zoom;
      const e0 = [10.5, 0, 4.6], t0 = [0, 0, -0.9], e1 = [6.25, 0.35, -0.35], t1 = [3, 0, -0.74];
      const az = view.px * mix(0.10, 0.16, z), el = view.py * mix(0.5, 0.35, z) - view.lift * 3.2;
      let eye = mix3(e0, e1, z);
      const c = Math.cos(az), s = Math.sin(az), piv = mix(0, 3, z);
      eye = [piv + (eye[0] - piv) * c - eye[1] * s, (eye[0] - piv) * s + eye[1] * c, eye[2] + el];
      const at = mix3(t0, t1, z), fw = norm(sub(at, eye)), roll = mix(6, 2.5, z) * Math.PI / 180;
      let rt = norm(cross(fw, [0, 0, 1])), up = cross(rt, fw);
      const cr = Math.cos(roll), sr = Math.sin(roll);
      [rt, up] = [rt.map((v, i) => v * cr + up[i] * sr), up.map((v, i) => v * cr - rt[i] * sr)];
      const fpx = Math.min(1.35 * ch, (wide ? 0.86 : 1.5) * cw) * mix(1, wide ? 1.05 : 1.12, z);
      const ox = wide ? mix(0.46, 0.04, z) : 0, oy = wide ? mix(0.02, 0.05, z) : 0;
      const sx = 2 * fpx / cw, sy = 2 * fpx / ch, n = 0.2, fr = 60, A = (fr + n) / (n - fr), B = 2 * fr * n / (n - fr);
      const m = [rt, up, fw.map((v) => -v)], tr = m.map((r) => -dot(r, eye));
      // projection * view, column-major, with the picture's centre moved by (ox, oy)
      const row = (a, b, k) => [0, 1, 2].map((i) => a * m[k][i] - b * m[2][i]).concat(a * tr[k] - b * tr[2]);
      const r0 = row(sx, ox, 0), r1 = row(sy, oy, 1), r2 = [0, 1, 2].map((i) => A * m[2][i]).concat(A * tr[2] + B), r3 = [0, 1, 2].map((i) => -m[2][i]).concat(-tr[2]);
      const vp = new Float32Array(16);
      [r0, r1, r2, r3].forEach((r, y) => r.forEach((v, x) => { vp[x * 4 + y] = v; }));
      const foc = mix(-dot(m[2], sub([3, 0, -0.7], eye)), -dot(m[2], sub([3.02, 0, -0.75], eye)), z);
      Object.assign(cam, { eye, vp, fpx, foc, ap: mix(0.13, 0.05, z) * fpx * (W / cw) });
    };
    const project = (p) => {
      const v = cam.vp, w = v[3] * p[0] + v[7] * p[1] + v[11] * p[2] + v[15];
      return [((v[0] * p[0] + v[4] * p[1] + v[8] * p[2] + v[12]) / w * 0.5 + 0.5) * stage.clientWidth, (0.5 - (v[1] * p[0] + v[5] * p[1] + v[9] * p[2] + v[13]) / w * 0.5) * stage.clientHeight, w];
    };
    const place = (i, x, y, z) => {
      const a = (i - view.f) * C.step, c = Math.cos(a), s = Math.sin(a);
      return [c * (C.radius + y) + s * x, s * (C.radius + y) - c * x, z - (i - view.f) * C.drop];
    };
    const pick = (mx, my) => {
      let best = -1, near = 1e9;
      const f = Math.round(view.f);
      for (let i = Math.max(0, f - 90); i <= Math.min(N - 1, f + 90); i++) {
        if (Math.cos((i - view.f) * C.step) < 0.15) continue;
        const h = C.radius * C.step / 2, q = [[h, C.cap[3]], [-h, C.cap[3]], [-h, C.plate[3] - C.plate[1]], [h, C.plate[3] - C.plate[1]]].map(([x, z]) => project(place(i, x, C.plate[2] / 2, z)));
        let inside = true;
        for (let k = 0, sg = 0; k < 4 && inside; k++) {
          const a = q[k], b = q[(k + 1) % 4], d = Math.sign((b[0] - a[0]) * (my - a[1]) - (b[1] - a[1]) * (mx - a[0]));
          if (sg && d !== sg) inside = false;
          sg = d;
        }
        if (inside && q[0][2] < near) { near = q[0][2]; best = i; }
      }
      return best;
    };

    // ---------------------------------------------------------------- drawing
    const typeGain = new Float32Array([1, 1, 1]), stateGain = new Float32Array([1, 1, 1, 1]);
    const look = { wave: 1e6, pick: -1, hot: -1, hotAmt: 0, pulse: 0, pulseAmt: 0, grad: C.grad, far: 0.62, bend: 2.6, edge: [0.16, 0.42, 0.012], brass: [1.7, 0.72, 0.07, 1.35] };
    const bind = (unit, t, kind = gl.TEXTURE_2D) => { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(kind, t); };
    const quad = (k, to, w, h) => {
      gl.useProgram(P[k].p);
      gl.bindFramebuffer(gl.FRAMEBUFFER, to);
      gl.viewport(0, 0, w, h);
      gl.bindVertexArray(empty);
      return P[k].u;
    };
    const tri = () => gl.drawArrays(gl.TRIANGLES, 0, 3);
    const layer = (at, n, front, w, h) => {
      const lens = [cam.ap * (front ? 1 : 1), 1 / cam.foc], fogz = [5.2, 8.6];
      const shared = (u) => {
        gl.uniform1f(u.uFocus, view.f); gl.uniform3fv(u.uEye, cam.eye); gl.uniformMatrix4fv(u.uVP, false, cam.vp); gl.uniform2fv(u.uLens, lens); gl.uniform2fv(u.uFog, fogz);
        gl.uniform1f(u.uWave, look.wave); gl.uniform1f(u.uPick ?? null, look.pick); gl.uniform2f(u.uHot, look.hot, look.hotAmt); gl.uniform3fv(u.uTypeGain, typeGain); gl.uniform4fv(u.uStateGain, stateGain);
      };
      const draw = (m) => {
        gl.bindVertexArray(m.vao);
        gl.bindBuffer(gl.ARRAY_BUFFER, inst);
        gl.vertexAttribPointer(4, 1, gl.FLOAT, false, 0, at * 4);
        gl.drawElementsInstanced(gl.TRIANGLES, m.n, gl.UNSIGNED_SHORT, 0, n);
      };
      gl.viewport(0, 0, w, h);
      gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.depthMask(true); gl.disable(gl.BLEND);
      gl.useProgram(P.metal.p);
      shared(P.metal.u);
      bind(0, leafTex); bind(1, glyphTex);
      gl.uniform4fv(P.metal.u.uTune, look.brass);
      [["cap", 0], ["node", 1], ["rail", 2]].forEach(([k, i]) => { gl.uniform1i(P.metal.u.uPart, i); draw(mesh[k]); });
      gl.depthMask(false); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      gl.useProgram(P.glass.p);
      const u = P.glass.u;
      shared(u);
      bind(1, front ? T.soft.t[0] : null);
      gl.uniform2f(u.uView, 1 / w, 1 / h); gl.uniform1f(u.uFront, front ? 1 : 0); gl.uniform2f(u.uPulse, look.pulse, look.pulseAmt); gl.uniform3fv(u.uEdge, look.edge);
      gl.uniform4f(u.uBend, look.bend * cam.fpx / 11 / stage.clientWidth, look.bend * cam.fpx / 11 / stage.clientHeight, 1.5, look.far); gl.uniform3fv(u.uGrad, look.grad);
      draw(mesh.plate);
      gl.disable(gl.BLEND); gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.depthMask(true);
    };

    let frameNo = 0;
    const render = () => {
      aim();
      // plates near enough to see, far side first, each side ordered back to front
      const lo = Math.max(0, Math.floor(view.f - 8.8 / C.drop)), hi = Math.min(END, Math.ceil(view.f + 8.8 / C.drop)), far = [], close = [];
      for (let i = lo; i <= hi; i++) {
        const p = place(i, 0, 0, -0.8), d = (p[0] - cam.eye[0]) ** 2 + (p[1] - cam.eye[1]) ** 2 + (p[2] - cam.eye[2]) ** 2;
        (p[0] < 0 ? far : close).push([d, i]);
      }
      const down = (a, b) => b[0] - a[0];
      far.sort(down); close.sort(down);
      far.concat(close).forEach((x, k) => { order[k] = x[1]; });
      gl.bindBuffer(gl.ARRAY_BUFFER, inst);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, order, 0, far.length + close.length);

      const rFar = Math.abs(cam.ap * (1 / cam.foc - 1 / (cam.foc + 7.2)));
      gl.bindFramebuffer(gl.FRAMEBUFFER, T.back.fb);
      gl.clearBufferfv(gl.COLOR, 0, [0, 0, 0, 1]); gl.clearBufferfv(gl.COLOR, 1, [rFar, 1, 0, 1]); gl.clearBufferfv(gl.DEPTH, 0, [1]);
      layer(0, far.length, false, T.back.w, T.back.h);
      bind(0, T.back.t[0]);
      gl.generateMipmap(gl.TEXTURE_2D);

      let u = quad("blur", T.soft.fb, T.soft.w, T.soft.h);
      const R = Math.max(1, rFar * 0.5);
      bind(0, T.back.t[0]); bind(1, T.back.t[1]);
      gl.uniform2f(u.uPx, 1 / T.soft.w, 1 / T.soft.h); gl.uniform3f(u.uR, R, Math.max(0, Math.log2(R * 0.28)), 0.5);
      tri();
      bind(0, T.soft.t[0]);
      gl.generateMipmap(gl.TEXTURE_2D);

      u = quad("copy", T.ms.fb, W, H);
      gl.clearBufferfv(gl.DEPTH, 0, [1]);
      bind(0, T.soft.t[0]);
      gl.uniform1f(u.uW, look.far);
      tri();
      layer(far.length, close.length, true, W, H);
      gl.bindFramebuffer(gl.READ_FRAMEBUFFER, T.ms.fb);
      for (const [k, to, filt] of [[0, T.color.fb, gl.NEAREST], [1, T.coc.fb, gl.NEAREST]]) {
        gl.readBuffer(gl.COLOR_ATTACHMENT0 + k);
        gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, to);
        gl.blitFramebuffer(0, 0, W, H, 0, 0, W, H, gl.COLOR_BUFFER_BIT, filt);
      }
      gl.bindFramebuffer(gl.READ_FRAMEBUFFER, null);

      u = quad("tile", T.tileA.fb, T.tileA.w, T.tileA.h);
      bind(0, T.coc.t[0]); gl.uniform1i(u.uMode, 0); tri();
      u = quad("tile", T.tileB.fb, T.tileB.w, T.tileB.h);
      bind(0, T.tileA.t[0]); gl.uniform1i(u.uMode, 1); tri();
      u = quad("dof", T.sharp.fb, W, H);
      bind(0, T.color.t[0]); bind(1, T.coc.t[0]); bind(2, T.tileB.t[0]);
      gl.uniform2f(u.uPx, 1 / W, 1 / H); tri();

      let src = T.sharp;
      for (const b of T.bloom) {
        u = quad("down", b.fb, b.w, b.h);
        bind(0, src.t[0]); gl.uniform2f(u.uPx, 1 / src.w, 1 / src.h); tri();
        src = b;
      }
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE);
      for (let i = T.bloom.length - 1; i > 0; i--) {
        const a = T.bloom[i], b = T.bloom[i - 1];
        u = quad("up", b.fb, b.w, b.h);
        bind(0, a.t[0]); gl.uniform2f(u.uPx, 0.5 / a.w, 0.5 / a.h); gl.uniform1f(u.uW, 0.85); tri();
      }
      gl.disable(gl.BLEND);

      u = quad("final", null, W, H);
      bind(0, T.sharp.t[0]); bind(1, T.bloom[0].t[0]); bind(2, lutTex, gl.TEXTURE_3D); bind(3, T.tileB.t[0]);
      gl.uniform2f(u.uPx, 1 / W, 1 / H);
      const wide = stage.clientWidth >= 900;
      gl.uniform4f(u.uMask, 0.28, 0.62, wide ? 0.8 * (1 - view.zoom) : 0, wide ? 0.14 : 0.2);
      gl.uniform3f(u.uMix, 0.035, 1, calm.matches ? 0 : frameNo++ % 64);
      tri();
    };

    // ---------------------------------------------------------------- the record shown beside the tree
    const show = (i, force) => {
      if (i === shown && !force) return;
      shown = i;
      const l = L[i], b = data.badges[l[5]] || ["neutral", "•", l[5]];
      const href = `research/${l[0]}/`;
      $("id").textContent = l[0];
      $("kind").textContent = `${data.labels[l[1]]} · ${l[8] ? `Verdict: ${l[8]} · ` : ""}${l[6]}`;
      $("title").textContent = l[3];
      $("link").href = href;
      const g = $("badge");
      g.className = `badge ${b[0]}`;
      g.firstElementChild.textContent = b[1];
      g.lastChild.textContent = ` ${b[2]}`;
      $("code").textContent = l[4];
      $("sum").textContent = `32 digits, sum 240, found at counter ${l[7]}`;
      range.setAttribute("aria-valuetext", `${l[0]}, ${data.labels[l[1]]}, ${b[2]}: ${l[3]}`);
    };
    let shown = -1;
    const range = $("range"), zoomBtn = $("zoom"), playBtn = $("play");

    // ---------------------------------------------------------------- motion
    const last = L.reduce((a, l, i) => (l[2] === 0 ? i : a), 0);
    const wanted = new URLSearchParams(location.search).get("leaf"), asked = L.findIndex((l) => l[0] === wanted);
    // open on the newest stretch of mostly confirmed plates, so the first view is lit
    const lit = (i) => L.slice(Math.max(0, i - 9), i + 8).filter((l) => l[2] === 0).length;
    let home = Math.max(0, last - 8);
    if (asked >= 0) home = asked;
    else for (let i = home; i > 8; i--) if (lit(i) >= 15) { home = i; break; }
    const m = { travel: null, vel: 0, drag: null, zoom: asked >= 0 ? 1 : 0, dir: -1, drift: 0, rest: 0, play: !calm.matches, intro: calm.matches ? 1 : 0, px: 0, py: 0, hot: -1 };
    const goal = { type: [1, 1, 1], state: [1, 1, 1, 1] };
    let onscreen = true, raf = 0, before = 0;

    const wake = () => { if (!dead && !raf && onscreen && !document.hidden) { before = 0; raf = requestAnimationFrame(tick); } };
    const goTo = (i, secs) => {
      const to = clamp(i, 0, N - 1), d = Math.abs(to - view.f);
      m.vel = 0; m.drift = 0; m.rest = 14;
      m.travel = { from: view.f, to, t: 0, d: calm.matches ? 0 : secs ?? clamp(0.45 + Math.log2(1 + d) * 0.21, 0.4, 2.1) };
      wake();
    };
    const setZoom = (z) => {
      m.zoom = z;
      m.rest = 14;
      stage.parentElement.classList.toggle("near", z > 0);
      zoomBtn.textContent = z ? "Step back" : "Look closer";
      zoomBtn.setAttribute("aria-pressed", String(z > 0));
      if (z) goTo(Math.round(m.travel ? m.travel.to : view.f));
      wake();
    };
    const setPlay = (on) => {
      m.play = on; m.rest = 0; m.drift = 0;
      playBtn.setAttribute("aria-pressed", String(!on));
      playBtn.lastElementChild.textContent = on ? "Pause motion" : "Resume motion";
      wake();
    };

    // Frames take too long: draw fewer pixels. If that does not help, pixels were not the problem (a throttled window, a
    // battery saver), so go back to full quality and leave it. Settle for the still only when nothing else is left.
    const pace = { avg: 0, n: 0, was: 0, done: false };
    const adapt = (ms) => {
      pace.avg = pace.avg ? mix(pace.avg, ms, 0.06) : ms;
      if (++pace.n < 50 || pace.done) return;
      if (pace.was && pace.avg > pace.was * 0.88) {
        pace.done = true;
        if (pace.avg > 90) return fallback();
        quality = 1;
        resize();
      } else if (pace.avg > 26 && quality > 0.4) { pace.was = pace.avg; quality *= 0.75; resize(); } else pace.was = 0;
      pace.n = 0;
    };

    const near = (a, b, k, dt) => { const d = b - a; return Math.abs(d) < 5e-4 ? b : a + d * (1 - Math.exp(-k * dt)); };
    const tick = (now) => {
      raf = 0;
      const gap = before ? (now - before) / 1000 : 0, dt = before ? clamp(gap, 0.001, 0.12) : 1 / 60;
      if (before && now - before < 250) adapt(now - before);
      if (dead) return;
      before = now;
      let busy = false;
      if (m.intro < 1) {
        m.intro = Math.min(1, m.intro + Math.max(dt, Math.min(gap, 0.4)) / 2.9); // by the clock, however slow the frames
        const e = 1 - Math.pow(1 - m.intro, 3);
        look.wave = m.intro < 1 ? home - 104 + e * 212 : 1e6;
        if (!m.travel && !m.drag) view.f = home - 13 * (1 - e);
        busy = true;
      } else if (m.travel) {
        const t = m.travel;
        t.t = t.d ? Math.min(1, t.t + dt / t.d) : 1;
        view.f = mix(t.from, t.to, ease(t.t));
        if (t.t >= 1) m.travel = null;
        busy = true;
      } else if (m.drag) busy = true;
      else if (Math.abs(m.vel) > 0.05) {
        view.f = clamp(view.f + m.vel * dt, 0, N - 1);
        m.vel *= Math.exp(-2.6 * dt);
        if (Math.abs(m.vel) <= 0.25 && m.zoom) goTo(Math.round(view.f), 0.5);
        busy = true;
      } else if (m.rest > 0) m.rest -= dt;
      if (m.play && m.intro >= 1 && !m.travel && !m.drag && Math.abs(m.vel) <= 0.05 && m.rest <= 0 && !m.zoom) {
        // idle: wind slowly back through the record, and turn round at either end
        if (view.f < 6) m.dir = 1; else if (view.f > last + 4) m.dir = -1;
        m.drift = near(m.drift, m.dir * 0.5, 0.8, dt);
        view.f += m.drift * dt;
      }
      busy ||= m.play && !m.zoom && m.intro >= 1;
      const z0 = view.zoom;
      view.zoom = near(view.zoom, m.zoom, calm.matches ? 1e3 : 3.4, dt);
      view.px = near(view.px, m.px, 2.6, dt);
      view.py = near(view.py, m.py, 2.6, dt);
      const amt = m.hot >= 0 && !m.drag ? 0.55 : 0;
      if (m.hot >= 0) look.hot = m.hot;
      look.hotAmt = near(look.hotAmt, amt, 9, dt);
      const focus = clamp(Math.round(m.travel ? m.travel.to : view.f), 0, N - 1);
      look.pick = m.hot >= 0 ? m.hot : focus;
      let fading = false;
      goal.type.forEach((g, i) => { const v = near(typeGain[i], g, 6, dt); fading ||= v !== typeGain[i]; typeGain[i] = v; });
      goal.state.forEach((g, i) => { const v = near(stateGain[i], g, 6, dt); fading ||= v !== stateGain[i]; stateGain[i] = v; });
      look.pulse = ((now / 1000) % 3.4) / 2.2;
      look.pulseAmt = calm.matches ? 0 : view.zoom;
      busy ||= view.zoom !== z0 || view.zoom > 0 && !calm.matches || view.px !== m.px || view.py !== m.py || look.hotAmt !== amt || fading || m.rest > 0;
      render();
      show(m.hot >= 0 ? m.hot : clamp(Math.round(view.f), 0, N - 1));
      if (document.activeElement !== range || !m.scrub) range.value = clamp(view.f, 0, N - 1);
      if (busy) raf = requestAnimationFrame(tick); else before = 0;
    };

    // ---------------------------------------------------------------- input
    const perLeaf = () => { aim(); return Math.max(24, C.radius * C.step * cam.fpx / cam.foc); };
    const at = (ev) => { const r = canvas.getBoundingClientRect(); return [ev.clientX - r.left, ev.clientY - r.top]; };
    stage.addEventListener("pointerdown", (ev) => {
      if (ev.button) return;
      m.intro = 1; look.wave = 1e6;
      m.drag = { x: ev.clientX, y: ev.clientY, f: view.f, k: perLeaf(), moved: false, last: ev.clientX, t: ev.timeStamp };
      m.travel = null; m.vel = 0; m.drift = 0;
      stage.setPointerCapture(ev.pointerId);
      wake();
    });
    stage.addEventListener("pointermove", (ev) => {
      const r = stage.getBoundingClientRect();
      if (ev.pointerType === "mouse" && !calm.matches) { m.px = clamp((ev.clientX - r.left) / r.width * 2 - 1, -1, 1); m.py = clamp((ev.clientY - r.top) / r.height * 2 - 1, -1, 1); }
      const d = m.drag;
      if (d) {
        if (Math.abs(ev.clientX - d.x) > 5) d.moved = true;
        if (d.moved) {
          view.f = clamp(d.f - (ev.clientX - d.x) / d.k, 0, N - 1);
          const dt = Math.max(1, ev.timeStamp - d.t) / 1000;
          m.vel = mix(m.vel, -(ev.clientX - d.last) / d.k / dt, 0.4);
          d.last = ev.clientX; d.t = ev.timeStamp; d.idle = performance.now();
          stage.classList.add("drag");
        }
      } else if (ev.pointerType === "mouse") {
        m.hot = pick(...at(ev));
        stage.classList.toggle("over", m.hot >= 0);
      }
      wake();
    });
    const release = (ev) => {
      const d = m.drag;
      if (!d) return;
      m.drag = null;
      stage.classList.remove("drag");
      m.rest = 8;
      if (!d.moved && ev.type === "pointerup") {
        m.vel = 0;
        const i = pick(...at(ev));
        if (i >= 0) { goTo(i); setZoom(1); goTo(i); } else if (m.zoom) setZoom(0);
      } else if (performance.now() - (d.idle || 0) > 90) m.vel = 0;
      else m.vel = clamp(m.vel, -60, 60);
      if (m.zoom && Math.abs(m.vel) <= 0.25 && !m.travel) goTo(Math.round(view.f), 0.4);
      wake();
    };
    stage.addEventListener("pointerup", release);
    stage.addEventListener("pointercancel", release);
    stage.addEventListener("pointerleave", () => { m.hot = -1; m.px = m.py = 0; stage.classList.remove("over"); wake(); });
    addEventListener("keydown", (ev) => { if (ev.key === "Escape" && m.zoom) setZoom(0); });
    range.max = N - 1;
    range.addEventListener("input", () => { m.scrub = true; goTo(Number(range.value), m.zoom ? 0.6 : 0.45); });
    range.addEventListener("change", () => { m.scrub = false; });
    zoomBtn.addEventListener("click", () => setZoom(m.zoom ? 0 : 1));
    playBtn.addEventListener("click", () => setPlay(!m.play));

    // the key doubles as a filter: everything else goes dark
    const keys = Array.from(ui.querySelectorAll("[data-only]"));
    const filter = (only) => {
      goal.type = [1, 1, 1]; goal.state = [1, 1, 1, 1];
      if (only) { const [k, v] = [only[0], Number(only[1])], g = k === "t" ? goal.type : goal.state; g.forEach((_, i) => { g[i] = i === v ? 1.25 : 0.035; }); }
      keys.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.only === only)));
      ui.querySelector(".strip").dataset.show = only || "";
      if (only) {
        const [k, v] = [only[0] === "t" ? 1 : 2, Number(only[1])], c = Math.round(view.f);
        let best = -1;
        L.forEach((l, i) => { if (l[k] === v && (best < 0 || Math.abs(i - c) < Math.abs(best - c))) best = i; });
        if (best >= 0) goTo(best);
      }
      wake();
    };
    let only = null;
    keys.forEach((b) => { b.disabled = false; });
    keys.forEach((b) => b.addEventListener("click", () => { only = only === b.dataset.only ? null : b.dataset.only; filter(only); }));

    // ---------------------------------------------------------------- life cycle
    stage.prepend(canvas);
    canvas.addEventListener("webglcontextlost", (ev) => { ev.preventDefault(); cancelAnimationFrame(raf); fallback(); });
    new ResizeObserver(() => { if (dead) return; resize(); if (!raf) render(); }).observe(stage);
    new IntersectionObserver((es) => { onscreen = es[es.length - 1].isIntersecting; wake(); }).observe(stage);
    document.addEventListener("visibilitychange", wake);
    addEventListener("scroll", () => {
      const r = stage.getBoundingClientRect();
      if (r.bottom > 0) { view.lift = clamp(-r.top / r.height, 0, 1); wake(); }
    }, { passive: true });
    calm.addEventListener("change", () => setPlay(!calm.matches));
    look.wave = m.intro < 1 ? home - 104 : 1e6;
    view.f = home; view.zoom = m.zoom;
    if (m.zoom) setZoom(1);
    setPlay(m.play);
    resize();
    // some devices accept these formats and then cannot draw to them: find out now, while the still can take over
    const sound = Object.values(T).flat().every((t) => { gl.bindFramebuffer(gl.FRAMEBUFFER, t.fb); return gl.checkFramebufferStatus(gl.FRAMEBUFFER) === gl.FRAMEBUFFER_COMPLETE; });
    if (!sound) throw new Error("this device cannot draw to the render targets");
    render();
    const err = gl.getError();
    if (err) throw new Error(`WebGL error ${err}`);
    show(home, true);
    ui.classList.add("live");
    stage.classList.add("on");
    wake();
  };

  start().catch((e) => { console.error(e); fallback(); });
})();
