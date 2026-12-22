import {registerHooks} from 'node:module';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {homedir} from 'node:os';
import {pathToFileURL} from 'node:url';
const {prompt,schema} = JSON.parse(readFileSync(0,'utf8'));
const url=pathToFileURL((process.env.QUOD_LOOP || homedir()+'/quod-loop')+'/src/luna_transport.ts').href;
const source=readFileSync(new URL(url),'utf8');
if(createHash('sha256').update(source).digest('hex')!=='51a26e9112714a427494630eefb1e2b6fc7315bc11f0ce9ced770b5bde343678') throw Error('transport version changed');
const needle='params: { threadId, input:';
if(!source.includes(needle)) throw Error('missing turn/start');
if(schema) registerHooks({load(u,c,next) {
  if(u!==url) return next(u,c);
  return {format:'module-typescript',shortCircuit:true,source:source.replace(needle, 'params: { outputSchema:'+JSON.stringify(schema)+', threadId, input:')};
}});
const {requestIsolatedLuna}=await import(url);
let usage;
const answer=await requestIsolatedLuna(prompt,{onTurn:u=>usage=u});
console.log(JSON.stringify({answer,usage,schemaRequested:!!schema}));
