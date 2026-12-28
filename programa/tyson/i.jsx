import React from 'react';
import {registerRoot,Composition,AbsoluteFill,OffthreadVideo,staticFile,useCurrentFrame,useVideoConfig,spring,interpolate,random} from 'remotion';
import H from './h.json';const HITS=H.HITS;
const Bar=({name,hp,color,flip})=><div style={{width:450,transform:flip?'scaleX(-1)':''}}>
 <div style={{font:'900 40px sans-serif',color:'#fff',textShadow:'0 4px 0 #000',transform:flip?'scaleX(-1)':'',textAlign:flip?'right':'left'}}>{name}</div>
 <div style={{height:38,border:'6px solid #111',borderRadius:12,background:'#3a2030',overflow:'hidden'}}><div style={{width:hp+'%',height:'100%',background:color}}/></div></div>;
const V=()=>{const f=useCurrentFrame(),{fps}=useVideoConfig(),t=f/fps;
 const last=[...HITS].reverse().find(h=>t>=h),k=last===undefined?9:t-last,a=Math.exp(-k*11);
 const zoom=1.02+.09*a,x=(random('x'+f)-.5)*46*a,y=(random('y'+f)-.5)*46*a;
 const seg=H.K.find(([a,b])=>t>=a&&t<b),val=n=>{let v=seg[2][0][n];for(const p of seg[2])if(t>=p[0])v=interpolate(t,[p[0],p[0]+.25],[v,p[n]],{extrapolateRight:'clamp'});return v};
 const vos=seg?val(1):0,ty=seg?val(2):0;
 const inn=spring({frame:f,fps,config:{damping:12}});
 return <AbsoluteFill style={{background:'#000'}}>
  <OffthreadVideo src={staticFile('a.mp4')} style={{transform:`translate(${x}px,${y}px) scale(${zoom})`}}/>
  <AbsoluteFill style={{boxShadow:`inset 0 0 ${220*a}px ${60*a}px rgba(255,40,20,.8)`}}/>
  {seg&&<div style={{position:'absolute',top:60+(inn-1)*260,left:50,right:50,display:'flex',justifyContent:'space-between'}}>
   <Bar name="VOS" hp={vos} color={vos>50?'#5fd07a':'#ffb020'}/><Bar name="TYSON" hp={ty} color="#e8433f" flip/></div>}
 </AbsoluteFill>};
registerRoot(()=><Composition id="p" component={V} durationInFrames={H.N} fps={30} width={1080} height={1920}/>);
